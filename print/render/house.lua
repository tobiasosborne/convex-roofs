--[[
house.lua — pandoc Lua filter for the house Markdown of convex-roofs (print/FORMAT.md).
Adapted from PicoGPT.jl's web/src/lib/server/book.lua (same owner).

Input: one document — a node (`id:` in the front matter) or a whole document
(`doc: dictionary|summary|plan|overview`). Output: an HTML fragment (the body of
<article> or of <section class="node">) following the HTML contract of print/PLAN.md.

Metadata in (-M):
  kind      node | doc                     (default: node if front matter has id)
  prefix    id prefix for every id (node id); default: the node id, or '' for documents
  nodehref  href template for node refs, '%s' = node id      (default '#%s')
  dicthref  href template for dictionary refs, '%s' = entry id (default 'dictionary.html#%s')
  index     path of a JSON file {present:[ids], dag:[ids], dict:[ids]} (optional)

Machine-readable markers consumed by render.mjs:
  <!--DOCMETA {...}-->               title, status, depends, toc, counts, warnings, targets
  <tex-m>…</tex-m>                   inline maths (TeX, HTML-escaped)
  <tex-d data-src="…">…</tex-d>      display maths: content = TeX to render (with \tag{n}
                                     inserted, \label removed), data-src = TeX as written
  <!--CONT-->                        at the start of a <p> that continues after a display
  <roofs-svg data-src="…" data-fig="…"></roofs-svg>
                                     a figure's picture: render.mjs inlines the SVG file
]]

local kind, prefix = nil, nil
local nodehref, dicthref = '#%s', 'dictionary.html#%s'
local index = nil            -- {present=set, dag=set, dict=set} or nil when unknown
local docid = nil
local warnings = {}
local targets = {}           -- local id (as written) -> {text=, kind=, href=}
local eqno, inline_count, display_count, numbered_count = 0, 0, 0, 0
local figno = 0
local headers = {}           -- toc entries {level, id, num, content}
local seccount = {0, 0, 0}

local function warn(msg) table.insert(warnings, msg) end

local function esc(s)
  return (s:gsub('&', '&amp;'):gsub('<', '&lt;'):gsub('>', '&gt;'):gsub('"', '&quot;'))
end

local function json(v) return pandoc.json.encode(v) end

local function raw(s) return pandoc.RawInline('html', s) end
local function rawb(s) return pandoc.RawBlock('html', s) end

local function has(el, cls) return el.classes and el.classes:includes(cls) end

local function pid(id)
  if not id or id == '' then return id end
  if prefix and prefix ~= '' then
    if id:sub(1, #prefix + 1) == prefix .. '-' then return id end
    return prefix .. '-' .. id
  end
  return id
end

local function set_of(list)
  local s = {}
  if type(list) == 'table' then for _, v in ipairs(list) do s[tostring(v)] = true end end
  return s
end

local function fmt(tpl, id) return (tpl:gsub('%%s', (id:gsub('%%', '%%%%')))) end

-- ── metadata ──────────────────────────────────────────────────────────────
local function read_meta(meta)
  local function s(k) return meta[k] and pandoc.utils.stringify(meta[k]) or nil end
  docid = s('id')
  kind = s('kind') or (docid and 'node' or 'doc')
  prefix = s('prefix') or (kind == 'node' and docid or '')
  nodehref = s('nodehref') or nodehref
  dicthref = s('dicthref') or dicthref
  local ipath = s('index')
  if ipath and ipath ~= '' then
    local fh = io.open(ipath, 'r')
    if fh then
      local ok, data = pcall(pandoc.json.decode, fh:read('a'), false)
      fh:close()
      if ok and type(data) == 'table' then
        index = { present = set_of(data.present), dag = set_of(data.dag), dict = set_of(data.dict),
                  dict_known = data.dict ~= nil }
      end
    end
  end
end

-- ── maths ─────────────────────────────────────────────────────────────────
-- Split the body of an environment into its lines (top-level `\\`), ignoring `\\`
-- inside braces or nested \begin…\end.
local function split_lines(body)
  local lines, depth, envdepth, start, i = {}, 0, 0, 1, 1
  local n = #body
  while i <= n do
    local c = body:sub(i, i)
    if c == '\\' then
      local nx = body:sub(i + 1, i + 1)
      if nx == '\\' and depth == 0 and envdepth == 0 then
        table.insert(lines, body:sub(start, i - 1))
        -- keep an optional [dim] with the separator
        local j = i + 2
        local opt = body:match('^%s*%b[]', j)
        if opt then j = j + #opt end
        table.insert(lines, body:sub(i, j - 1))  -- separator token
        start = j; i = j
      elseif body:sub(i, i + 5) == '\\begin' then envdepth = envdepth + 1; i = i + 6
      elseif body:sub(i, i + 3) == '\\end' then envdepth = envdepth - 1; i = i + 4
      else i = i + 2 end
    else
      if c == '{' then depth = depth + 1 elseif c == '}' then depth = depth - 1 end
      i = i + 1
    end
  end
  table.insert(lines, body:sub(start))
  return lines   -- line, sep, line, sep, …, line
end

local PERLINE = { align = true, alignat = true, gather = true }
local WHOLE = { equation = true, multline = true }

-- Number a display. Returns tex_to_render, labels {label=number}, first number or nil.
-- `numbered` is true for `$$…$$ {#eq-…}`. Environments that LaTeX numbers are numbered
-- whether or not they carry a label, as LaTeX does.
local function number_display(tex, numbered)
  local labels, first = {}, nil
  local envname, body, rest
  local pre, name, b, post = tex:match('^(%s*)\\begin{(%a+)}(.*)\\end{%2}(%s*)$')
  if name then envname, body = name, b end
  local function strip_labels(s)
    local found = nil
    s = s:gsub('\\label%s*(%b{})', function(l) found = l:sub(2, -2); return '' end)
    return s, found
  end
  if envname and PERLINE[envname] then
    local parts = split_lines(body)
    -- an alignat has its column count as first argument; leave it in the first line
    for k = 1, #parts, 2 do
      local line = parts[k]
      local is_last = (k == #parts)
      if is_last and line:match('^%s*$') then break end  -- trailing \\ before \end
      local l, lab = strip_labels(line)
      if l:match('\\nonumber') or l:match('\\notag') then
        l = l:gsub('\\nonumber', '\\notag')
      elseif l:match('\\tag%*?%s*{') then
        -- the author's own tag: kept, not counted
      else
        eqno = eqno + 1; numbered_count = numbered_count + 1
        first = first or eqno
        l = l .. '\\tag{' .. eqno .. '}'
        if lab then labels[lab] = eqno end
      end
      parts[k] = l
    end
    return pre .. '\\begin{' .. envname .. '}' .. table.concat(parts) .. '\\end{' .. envname .. '}' .. post, labels, first
  elseif envname and WHOLE[envname] then
    local l, lab = strip_labels(body)
    if l:match('\\tag%*?%s*{') or l:match('\\nonumber') or l:match('\\notag') then
      return pre .. '\\begin{' .. envname .. '}' .. l .. '\\end{' .. envname .. '}' .. post, labels, nil
    end
    eqno = eqno + 1; numbered_count = numbered_count + 1
    if lab then labels[lab] = eqno end
    return pre .. '\\begin{' .. envname .. '}' .. l .. '\\tag{' .. eqno .. '}\\end{' .. envname .. '}' .. post, labels, eqno
  elseif numbered then
    local l, lab = strip_labels(tex)
    eqno = eqno + 1; numbered_count = numbered_count + 1
    if lab then labels[lab] = eqno end
    return l, labels, eqno, true    -- single line: the number goes into <span class="eqno">
  end
  -- unnumbered; a stray \label is removed so that Temml does not make an id of it
  local l, lab = strip_labels(tex)
  if lab then warn('label {' .. lab .. '} in an unnumbered display: ignored') end
  return l, labels, nil
end

local function math_inline(el)
  if el.mathtype == 'DisplayMath' then
    display_count = display_count + 1
    local l = number_display(el.text, false)
    return raw('<tex-d data-src="' .. esc(el.text) .. '">' .. esc(l) .. '</tex-d>')
  end
  inline_count = inline_count + 1
  return raw('<tex-m>' .. esc(el.text) .. '</tex-m>')
end

-- Build the equation block for one display maths element.
local function equation_block(el, label, punct)
  display_count = display_count + 1
  local tex, labels, first, single = number_display(el.text, label ~= nil)
  local id = nil
  if label then
    id = pid(label)
    targets[label] = { text = '(' .. tostring(first) .. ')', kind = 'eq', href = '#' .. id }
  end
  local anchors = {}
  for lab, n in pairs(labels) do
    local aid = pid(lab)
    targets[lab] = { text = '(' .. n .. ')', kind = 'eq', href = '#' .. aid }
    if lab ~= label then table.insert(anchors, '<span class="eq-anchor" id="' .. esc(aid) .. '"></span>') end
  end
  table.sort(anchors)
  local h = '<div class="equation' .. (first and ' numbered' or '') .. '"' ..
    (id and (' id="' .. esc(id) .. '"') or '') .. '>' .. table.concat(anchors) ..
    '<tex-d data-src="' .. esc(el.text) .. '">' .. esc(tex) .. '</tex-d>' ..
    (punct and ('<span class="eq-punct">' .. esc(punct) .. '</span>') or '') ..
    ((single and first) and ('<span class="eqno">(' .. first .. ')</span>') or '') .. '</div>'
  return rawb(h)
end

local function trim_inlines(ils)
  while #ils > 0 and (ils[1].t == 'Space' or ils[1].t == 'SoftBreak' or ils[1].t == 'LineBreak') do ils:remove(1) end
  while #ils > 0 and (ils[#ils].t == 'Space' or ils[#ils].t == 'SoftBreak' or ils[#ils].t == 'LineBreak') do ils:remove(#ils) end
  return ils
end

-- A paragraph that contains display maths is split around it.
local function split_para(el)
  local has_display = false
  for _, x in ipairs(el.content) do
    if x.t == 'Math' and x.mathtype == 'DisplayMath' then has_display = true; break end
  end
  if not has_display then return nil end
  local out, cur, cont = {}, pandoc.Inlines({}), false
  local function flush()
    trim_inlines(cur)
    if #cur > 0 then
      if cont then cur:insert(1, raw('<!--CONT-->')) end
      table.insert(out, el.t == 'Plain' and pandoc.Plain(cur) or pandoc.Para(cur))
    end
    cur = pandoc.Inlines({})
  end
  local ils = el.content
  local i = 1
  while i <= #ils do
    local x = ils[i]
    if x.t == 'Math' and x.mathtype == 'DisplayMath' then
      flush()
      local j = i + 1
      local label = nil
      -- `$$ … $$ {#eq-name}`: the attribute right after the closing $$
      local k = j
      while ils[k] and (ils[k].t == 'Space') do k = k + 1 end
      if ils[k] and ils[k].t == 'Str' then
        local lab, after = ils[k].text:match('^{#([%w%-_:%.]+)}(.*)$')
        if lab then
          label = lab
          if after ~= '' then ils[k] = pandoc.Str(after); j = k else j = k + 1 end
        end
      end
      -- punctuation that follows the display belongs to it
      local punct = nil
      if ils[j] and ils[j].t == 'Str' then
        local p, rest = ils[j].text:match('^([%.,;:]+)(.*)$')
        if p then
          punct = p
          if rest ~= '' then ils[j] = pandoc.Str(rest) else j = j + 1 end
        end
      end
      table.insert(out, equation_block(x, label, punct))
      cont = true
      i = j
    else
      cur:insert(x)
      i = i + 1
    end
  end
  flush()
  return out
end

-- ── structure ─────────────────────────────────────────────────────────────
local ENV_LABEL = {
  statement = 'Statement', remark = 'Remark', definition = 'Definition', lemma = 'Lemma',
  theorem = 'Theorem', proposition = 'Proposition', corollary = 'Corollary',
  example = 'Example', claim = 'Claim', conjecture = 'Conjecture', question = 'Question',
  note = 'Note', check = 'Check',
}
local ENV_ORDER = { 'statement', 'remark', 'definition', 'lemma', 'theorem', 'proposition',
  'corollary', 'example', 'claim', 'conjecture', 'question', 'note', 'check' }

local function md_inlines(s)
  local d = pandoc.read(s, 'markdown+smart')
  if #d.blocks == 0 then return pandoc.Inlines({}) end
  return pandoc.utils.blocks_to_inlines(d.blocks)
end

-- Put `lead` (a list of inlines) at the head of the first paragraph of `blocks`.
local function lead_in(blocks, lead)
  local first = blocks[1]
  if first and (first.t == 'Para' or first.t == 'Plain') then
    local c = pandoc.Inlines({})
    for _, x in ipairs(lead) do c:insert(x) end
    c:insert(pandoc.Space())
    for _, x in ipairs(first.content) do c:insert(x) end
    first.content = c
  else
    table.insert(blocks, 1, pandoc.Para(lead))
  end
  return blocks
end

local process_blocks  -- forward

local function attr_html(id, classes, extra)
  local s = ' class="' .. table.concat(classes, ' ') .. '"'
  if id and id ~= '' then s = s .. ' id="' .. esc(id) .. '"' end
  return s .. (extra or '')
end

local function other_classes(el, skip)
  local out = {}
  for _, c in ipairs(el.classes) do if c ~= skip then table.insert(out, c) end end
  return out
end

local function hyp_div(el, ctx)
  local tag = el.identifier ~= '' and el.identifier or (el.attributes.tag or '?')
  if el.identifier == '' then warn('hypothesis without an id (write ::: {.hyp #H1})') end
  local id = pid(tag)
  targets[tag] = { text = tag, kind = 'hyp', href = '#' .. id }
  local out = { rawb('<div' .. attr_html(id, { 'hyp' }) .. '><span class="hyp-tag">' .. esc(tag) .. '</span><div class="hyp-body">') }
  for _, b in ipairs(process_blocks(el.content, ctx)) do table.insert(out, b) end
  table.insert(out, rawb('</div></div>'))
  return out
end

local function env_div(el, name, ctx)
  local id = el.identifier ~= '' and pid(el.identifier) or nil
  -- a title that begins with a number ("1\\. The covariance …", "2") carries the statement's number
  local t0 = el.attributes.title
  if t0 and not el.attributes.number then
    local n, rest = t0:match('^%s*(%d+)\\?%.%s+(.*)$')
    if not n then n = t0:match('^%s*(%d+)%s*$'); rest = '' end
    if n then el.attributes.number = n; el.attributes.title = rest end
  end
  local lead = { raw('<span class="env-label">' .. ENV_LABEL[name] ..
    (el.attributes.number and (' ' .. esc(el.attributes.number)) or '') .. '</span>') }
  local title = el.attributes.title
  if title and title ~= '' then
    table.insert(lead, pandoc.Space())
    table.insert(lead, raw('<span class="env-title">('))
    for _, x in ipairs(md_inlines(title)) do table.insert(lead, x) end
    table.insert(lead, raw(')</span>'))
  end
  table.insert(lead, pandoc.Str('.'))
  if el.identifier ~= '' then
    targets[el.identifier] = { text = ENV_LABEL[name] .. (el.attributes.number and (' ' .. el.attributes.number) or ''),
      kind = name, href = '#' .. id }
  end
  local body = process_blocks(el.content, ctx)
  -- a check paragraph that already says "Check." keeps its own words
  if name == 'check' and body[1] and (body[1].t == 'Para' or body[1].t == 'Plain') then
    local first = body[1].content[1]
    local s = pandoc.utils.stringify(body[1].content):sub(1, 6)
    if (first and first.t == 'Strong') or s == 'Check.' or s == 'Check:' then lead = nil end
  end
  if lead then body = lead_in(body, lead) end
  local classes = { name }
  for _, c in ipairs(other_classes(el, name)) do table.insert(classes, c) end
  local out = { rawb('<div' .. attr_html(id, classes) .. '>') }
  for _, b in ipairs(body) do table.insert(out, b) end
  table.insert(out, rawb('</div>'))
  return out
end

local function proof_div(el, ctx)
  local id = el.identifier ~= '' and pid(el.identifier) or nil
  local label = 'Proof'
  local out = { rawb('<div' .. attr_html(id, { 'proof' }) .. '>') }
  local title = el.attributes.title
  if title and title ~= '' then
    local d = pandoc.Plain(md_inlines(title))
    table.insert(out, rawb('<p class="proof-label">Proof <span class="proof-title">'))
    table.insert(out, d)
    table.insert(out, rawb('</span></p>'))
  else
    table.insert(out, rawb('<p class="proof-label">Proof</p>'))
  end
  local inner = { level = 0, counter = { n = 0 }, inproof = true }
  for _, b in ipairs(process_blocks(el.content, inner)) do table.insert(out, b) end
  table.insert(out, rawb('<span class="qed-mark" aria-hidden="true"></span></div>'))
  return out
end

local function step_div(el, ctx)
  local level = ctx.level + 1
  local qed = has(el, 'qed')
  local tag, plain
  if qed then
    tag = '⟨' .. level .. '⟩<span class="sc">qed</span>.'
    plain = '⟨' .. level .. '⟩QED'
  else
    ctx.counter.n = ctx.counter.n + 1
    tag = '⟨' .. level .. '⟩' .. ctx.counter.n .. '.'
    plain = '⟨' .. level .. '⟩' .. ctx.counter.n
  end
  if ctx.counter.qed and not qed then
    warn('step ' .. plain .. ' follows the qed step of its level')
  end
  if qed then ctx.counter.qed = true end
  local id = el.identifier ~= '' and pid(el.identifier) or nil
  if el.identifier ~= '' then targets[el.identifier] = { text = plain, kind = 'step', href = '#' .. id } end
  local classes = { 'step' }
  for _, c in ipairs(other_classes(el, 'step')) do table.insert(classes, c) end
  local out = { rawb('<div' .. attr_html(id, classes, ' data-level="' .. level .. '"') ..
    '><span class="step-tag">' .. tag .. '</span><div class="step-body">') }
  local inner = { level = level, counter = { n = 0 }, inproof = true }
  for _, b in ipairs(process_blocks(el.content, inner)) do table.insert(out, b) end
  table.insert(out, rawb('</div></div>'))
  return out
end

local function pf_div(el, ctx)
  local body = process_blocks(el.content, ctx)  -- sub-steps inside pf are children of the step
  body = lead_in(body, { raw('<span class="pf-label">Proof:</span>') })
  local out = { rawb('<div' .. attr_html(el.identifier ~= '' and pid(el.identifier) or nil, { 'pf' }) .. '>') }
  for _, b in ipairs(body) do table.insert(out, b) end
  table.insert(out, rawb('</div>'))
  return out
end

local function header_block(el, ctx)
  local id = el.identifier
  local num = nil
  local shift = ctx.hshift
  local level = math.min(el.level + shift, 6)
  local unnumbered = has(el, 'unnumbered') or has(el, '-')
  if kind == 'doc' and not unnumbered and level >= 2 and level <= 4 then
    local d = level - 1  -- h2 → 1, h3 → 2, h4 → 3
    seccount[d] = seccount[d] + 1
    for k = d + 1, 3 do seccount[k] = 0 end
    local parts = {}
    for k = 1, d do table.insert(parts, tostring(seccount[k])) end
    num = table.concat(parts, '.')
  end
  local newid = pid(id)
  if id ~= '' then
    targets[id] = { text = num and ('§' .. num) or pandoc.utils.stringify(el.content), kind = 'sec', href = '#' .. newid }
  end
  local content = pandoc.Inlines({})
  if num then content:insert(raw('<span class="secno">' .. num .. '</span> ')) end
  for _, x in ipairs(el.content) do content:insert(x) end
  local attrs = pandoc.Attr(newid, other_classes(el, 'unnumbered'), el.attributes)
  local h = pandoc.Header(level, content, attrs)
  table.insert(headers, { level = level, id = newid, num = num, content = el.content })
  return { h }
end

-- ── figures ───────────────────────────────────────────────────────────────
-- `![caption](figures/name.svg){#fig-name}` alone in a paragraph is a pandoc Figure. It becomes
--   <figure class="figure" id="fig-name" data-src="…"> <roofs-svg …/> <figcaption>
--     <span class="fig-label">Fig. 3</span> caption </figcaption></figure>
-- numbered in document order (per node in a node), cited as @fig-name → "Fig. 3".
-- Hooks carried for later (print/FORMAT.md "Figures"): web="…" (an interactive page that
-- replaces the picture on the web), film="…" (a film; print shows the picture as its still),
-- url="…" (the address printed under a film's still). Nothing is built from them yet.
local FIG_HOOKS = { 'web', 'film', 'url', 'width' }

local function figure_block(el, ctx)
  local img = nil
  pandoc.Blocks(el.content):walk({ Image = function(i) img = img or i end })
  if not img then return { el } end
  figno = figno + 1
  local label = el.identifier ~= '' and el.identifier or (img.identifier ~= '' and img.identifier or nil)
  if not label then warn('figure ' .. figno .. ' (' .. img.src .. ') has no id: write {#fig-name}') end
  local id = label and pid(label) or nil
  if label then targets[label] = { text = 'Fig. ' .. figno, kind = 'fig', href = '#' .. id } end
  local extra = ' data-src="' .. esc(img.src) .. '" data-figno="' .. figno .. '"'
  for _, k in ipairs(FIG_HOOKS) do
    local v = img.attributes[k] or el.attributes[k]
    if v then extra = extra .. ' data-' .. k .. '="' .. esc(v) .. '"' end
  end
  -- width (print/FORMAT.md "Figures"): `60%` of the measure, a length (`3in`, `8cm`, `200pt`),
  -- or `wide` (the measure and the outer margin, as a wide display). Read by doc.css through
  -- --fig-w on the figure; `wide` by print/paginate.js and screen.css through .figure-wide.
  local classes = { 'figure' }
  local w = img.attributes.width or el.attributes.width
  if w then
    w = w:gsub('%s+', '')
    local pct = w:match('^(%d+%.?%d*)%%$')
    if w == 'wide' then
      table.insert(classes, 'figure-wide')
    elseif pct and tonumber(pct) > 0 and tonumber(pct) <= 100 then
      extra = extra .. ' style="--fig-w: ' .. pct .. '%"'
    elseif (function() local u = w:match('^%d+%.?%d*(%a+)$'); return u == 'in' or u == 'cm' or u == 'mm' or u == 'pt' or u == 'px' or u == 'em' end)() then
      extra = extra .. ' style="--fig-w: ' .. w .. '"'
    else
      warn('figure ' .. figno .. ' (' .. img.src .. '): width "' .. w .. '" is not a percentage up to 100%, a length or "wide"; ignored')
    end
  end
  local cap = pandoc.Inlines({})
  if el.caption and el.caption.long and #el.caption.long > 0 then
    cap = pandoc.utils.blocks_to_inlines(el.caption.long)
  else
    cap = img.caption
  end
  local out = {
    rawb('<figure' .. attr_html(id, classes, extra) .. '>'),
    rawb('<div class="figure-art"><roofs-svg data-src="' .. esc(img.src) .. '" data-fig="' .. esc(id or ('fig' .. figno)) .. '"></roofs-svg></div>'),
    rawb('<figcaption><span class="fig-label">Fig. ' .. figno .. '</span> '),
    pandoc.Plain(cap),
    rawb('</figcaption></figure>'),
  }
  return out
end

-- `::: {.enum label="A1"}` around an ordered list: items labelled A1, A2, … (the digits of the
-- pattern count up). The list becomes <ol class="enum-list"> with the label at the head of each item.
local function enum_div(el, ctx)
  local pat = el.attributes.label
  local content = process_blocks(el.content, ctx)
  if pat then
    for _, b in ipairs(content) do
      if b.t == 'OrderedList' then
        local start = b.listAttributes and b.listAttributes.start or 1
        local items = {}
        for k, item in ipairs(b.content) do
          local n = start + k - 1
          local lab = pat:gsub('%d+', tostring(n), 1)
          local blocks = pandoc.List(item)
          blocks = lead_in(blocks, { raw('<span class="enum-label">' .. esc(lab) .. '</span>') })
          table.insert(items, blocks)
        end
        b = pandoc.BulletList(items)
        local i = nil
        for k, x in ipairs(content) do if x.t == 'OrderedList' then i = k; break end end
        content[i] = b
        break
      end
    end
  end
  local out = { rawb('<div' .. attr_html(el.identifier ~= '' and pid(el.identifier) or nil, el.classes) ..
    (pat and (' data-label="' .. esc(pat) .. '"') or '') .. '>') }
  for _, b in ipairs(content) do table.insert(out, b) end
  table.insert(out, rawb('</div>'))
  return out
end

local function generic_div(el, ctx)
  if el.identifier ~= '' then el.identifier = pid(el.identifier) end
  el.content = process_blocks(el.content, ctx)
  return { el }
end

local function div_block(el, ctx)
  if has(el, 'hyp') then return hyp_div(el, ctx) end
  if has(el, 'proof') then return proof_div(el, ctx) end
  if has(el, 'step') then return step_div(el, ctx) end
  if has(el, 'pf') then return pf_div(el, ctx) end
  for _, name in ipairs(ENV_ORDER) do
    if has(el, name) then return env_div(el, name, ctx) end
  end
  if has(el, 'enum') then return enum_div(el, ctx) end
  return generic_div(el, ctx)
end

process_blocks = function(blocks, ctx)
  local out = {}
  for _, b in ipairs(blocks) do
    local res
    if b.t == 'Div' then res = div_block(b, ctx)
    elseif b.t == 'Header' then res = header_block(b, ctx)
    elseif b.t == 'Figure' then res = figure_block(b, ctx)
    elseif b.t == 'Para' or b.t == 'Plain' then res = split_para(b) or { b }
    else
      -- lists, quotes, tables: displays inside them are split too, in document order
      res = { (b:walk({ Para = split_para, Plain = split_para })) }
    end
    for _, x in ipairs(res) do table.insert(out, x) end
  end
  return out
end

-- ── references (second pass) ──────────────────────────────────────────────
local function unresolved(id, text)
  warn('unresolved reference ' .. id)
  return raw('<a class="ref unresolved" data-ref="' .. esc(id) .. '">' .. esc(text or id) .. '</a>')
end

local function node_ref(id, content)
  local known = (not index) or index.present[id]
  if known then
    return { raw('<a class="ref ref-node" href="' .. esc(fmt(nodehref, id)) .. '">'), content, raw('</a>') }
  elseif index and index.dag[id] then
    -- a row of dag.md that has no node file yet: named, not linked
    return { raw('<a class="ref ref-node absent" data-node="' .. esc(id) .. '">'), content, raw('</a>') }
  end
  warn('unresolved reference to node ' .. id)
  return { raw('<a class="ref ref-node unresolved" data-ref="' .. esc(id) .. '">'), content, raw('</a>') }
end

local function cite(el)
  local out = pandoc.Inlines({})
  for k, c in ipairs(el.citations) do
    if k > 1 then out:insert(pandoc.Str(',')); out:insert(pandoc.Space()) end
    for _, x in ipairs(c.prefix or {}) do out:insert(x) end
    if c.prefix and #c.prefix > 0 then out:insert(pandoc.Space()) end
    local t = targets[c.id]
    if t then
      local text = t.text
      if c.mode == 'SuppressAuthor' then text = text:gsub('^%((.*)%)$', '%1'):gsub('^§', ''):gsub('^Fig%. ', '') end
      out:insert(raw('<a class="ref ref-' .. t.kind .. '" href="' .. esc(t.href) .. '">' .. esc(text) .. '</a>'))
    elseif c.id:match('^[%l%d%-]+:.+$') then
      -- `@node:label`, a label of another node: resolved by render.mjs from that node's numbering
      out:insert(raw('<a class="ref xref" data-xref="' .. esc(c.id) .. '" data-mode="' .. c.mode .. '">@' .. esc(c.id) .. '</a>'))
    elseif index and (index.present[c.id] or index.dag[c.id]) then
      for _, x in ipairs(node_ref(c.id, pandoc.Str(c.id))) do out:insert(x) end
    else
      out:insert(unresolved(c.id, '@' .. c.id))
    end
    for _, x in ipairs(c.suffix or {}) do out:insert(x) end
  end
  return out
end

local function usehyp(el)
  local s = pandoc.utils.stringify(el.content)
  local out = pandoc.Inlines({ raw('<strong class="usehyp">') })
  local pos = 1
  -- several hypotheses may be named in one span (H1--H3, H1, H2)
  for a, tag, b in s:gmatch('()(%u+%d+)()') do
    if a > pos then out:insert(pandoc.Str(s:sub(pos, a - 1))) end
    local t = targets[tag]
    if t and t.kind == 'hyp' then
      out:insert(raw('<a href="' .. esc(t.href) .. '">' .. esc(tag) .. '</a>'))
    else
      -- as \usehyp did in LaTeX: bold, not linked; the author is told
      warn('hypothesis ' .. tag .. ' is cited but not stated in this document')
      out:insert(raw('<span class="unlinked">' .. esc(tag) .. '</span>'))
    end
    pos = b
  end
  if pos == 1 then out:insert(unresolved(s, s))
  elseif pos <= #s then out:insert(pandoc.Str(s:sub(pos))) end
  out:insert(raw('</strong>'))
  return out
end

local function span(el)
  if has(el, 'usehyp') then return usehyp(el) end
  if has(el, 'node') then
    local id = el.attributes.ref or pandoc.utils.stringify(el.content)
    id = id:gsub('^`', ''):gsub('`$', '')
    local res = pandoc.Inlines({})
    for _, x in ipairs(node_ref(id, el.content)) do
      if x.t then res:insert(x) else for _, y in ipairs(x) do res:insert(y) end end
    end
    return res
  end
  if has(el, 'dict') then
    local ref = el.attributes.ref or pandoc.utils.stringify(el.content)
    if index and index.dict_known and not index.dict[ref] then
      warn('unresolved reference to dictionary entry ' .. ref)
      local r = pandoc.Inlines({ raw('<a class="ref ref-dict unresolved" data-ref="' .. esc(ref) .. '">') })
      r:extend(el.content); r:insert(raw('</a>'))
      return r
    end
    local r = pandoc.Inlines({ raw('<a class="ref ref-dict" href="' .. esc(fmt(dicthref, ref)) .. '">') })
    r:extend(el.content); r:insert(raw('</a>'))
    return r
  end
  if el.identifier ~= '' then el.identifier = pid(el.identifier); return el end
  return nil
end

local function link(el)
  local id = el.target:match('^#(.+)$')
  if id then
    local t = targets[id]
    if t then el.target = t.href
    elseif kind == 'node' then warn('link to #' .. id .. ' has no target in this node') end
  end
  return el
end

-- Unicode super- and subscripts in inline code (print/FORMAT.md, deviation 10). The code face,
-- Courier Prime, has of these only ¹ ² ³ ⁴ (its cmap, all three weights, read with fontTools);
-- no house face has the subscripts, so the browser would set them in a fallback face. A maximal
-- run of superscripts (subscripts) that holds a character the face lacks is set as
-- <sup>…</sup> (<sub>…</sub>) of the characters' NFKC forms in the code face: ₁₂ → <sub>12</sub>,
-- ₊ → <sub>+</sub>, ⁻ → − (U+2212), ⁿ → <sup>n</sup>. A run the face can set (r², 2³) is left.
-- Fenced code blocks (`.output` included) are CodeBlock, not Code, and are never touched.
local CODE_SUP = {
  ['⁰'] = '0', ['¹'] = '1', ['²'] = '2', ['³'] = '3', ['⁴'] = '4', ['⁵'] = '5', ['⁶'] = '6',
  ['⁷'] = '7', ['⁸'] = '8', ['⁹'] = '9', ['⁺'] = '+', ['⁻'] = '−', ['⁼'] = '=', ['⁽'] = '(',
  ['⁾'] = ')', ['ⁱ'] = 'i', ['ⁿ'] = 'n', ['ᵀ'] = 'T',
}
local CODE_SUB = {
  ['₀'] = '0', ['₁'] = '1', ['₂'] = '2', ['₃'] = '3', ['₄'] = '4', ['₅'] = '5', ['₆'] = '6',
  ['₇'] = '7', ['₈'] = '8', ['₉'] = '9', ['₊'] = '+', ['₋'] = '−', ['₌'] = '=', ['₍'] = '(',
  ['₎'] = ')', ['ₐ'] = 'a', ['ₑ'] = 'e', ['ₒ'] = 'o', ['ₓ'] = 'x', ['ₕ'] = 'h', ['ₖ'] = 'k',
  ['ₗ'] = 'l', ['ₘ'] = 'm', ['ₙ'] = 'n', ['ₚ'] = 'p', ['ₛ'] = 's', ['ₜ'] = 't', ['ᵢ'] = 'i',
  ['ᵣ'] = 'r', ['ᵤ'] = 'u', ['ᵥ'] = 'v', ['ⱼ'] = 'j',
}
local CODE_FACE_HAS = { ['¹'] = true, ['²'] = true, ['³'] = true, ['⁴'] = true }

local function code_scripts(el)
  local runs, rk, cur, lacks, any = {}, nil, {}, false, false
  local function flush()
    if rk then table.insert(runs, { kind = rk, chars = cur, lacks = lacks }) end
    rk, cur, lacks = nil, {}, false
  end
  for _, cp in utf8.codes(el.text) do
    local c = utf8.char(cp)
    local k = CODE_SUP[c] and 'sup' or CODE_SUB[c] and 'sub' or 'text'
    if k ~= rk then flush(); rk = k end
    table.insert(cur, c)
    if k ~= 'text' and not CODE_FACE_HAS[c] then lacks = true; any = true end
  end
  flush()
  if not any then return nil end
  local out = {}
  for _, r in ipairs(runs) do
    local s = table.concat(r.chars)
    if r.kind == 'text' or not r.lacks then
      table.insert(out, esc(s))
    else
      local map = r.kind == 'sup' and CODE_SUP or CODE_SUB
      local t = {}
      for _, c in ipairs(r.chars) do table.insert(t, map[c]) end
      table.insert(out, '<' .. r.kind .. '>' .. esc(table.concat(t)) .. '</' .. r.kind .. '>')
    end
  end
  local attrs = ''
  if #el.classes > 0 then attrs = ' class="' .. esc(table.concat(el.classes, ' ')) .. '"' end
  if el.identifier ~= '' then attrs = attrs .. ' id="' .. esc(el.identifier) .. '"' end
  for k, v in pairs(el.attributes) do attrs = attrs .. ' data-' .. esc(k) .. '="' .. esc(v) .. '"' end
  return raw('<code' .. attrs .. '>' .. table.concat(out) .. '</code>')
end

local note_count = 0
local function note(el)
  note_count = note_count + 1
  local body = pandoc.utils.blocks_to_inlines(el.content, { pandoc.Space() })
  local r = pandoc.Inlines({ raw('<span class="footnote" id="' .. esc(pid('fn' .. note_count)) .. '">') })
  r:extend(body); r:insert(raw('</span>'))
  return r
end

-- ── document ──────────────────────────────────────────────────────────────
local function inline_html(inlines)
  local d = pandoc.Pandoc({ pandoc.Plain(inlines) })
  d = d:walk({ Cite = cite, Span = span, Note = note })
  d = d:walk({ Math = math_inline, Code = code_scripts })
  local h = pandoc.write(d, 'html5', { wrap_text = 'none' })
  return (h:gsub('^%s+', ''):gsub('%s+$', ''))
end

local function min_header_level(blocks)
  local m = 99
  pandoc.Pandoc(blocks):walk({ Header = function(h) if h.level < m then m = h.level end end })
  return m
end

local function run(d)
  read_meta(d.meta)
  -- a line starting `@label.` or `(@label)` is pandoc's example list: every @label of the file
  -- then prints that example's number. Never wanted in the house format: a build error.
  d:walk({ OrderedList = function(l)
    if l.listAttributes and l.listAttributes.style == 'Example' then
      warn('unresolved reference: a line starts with @label. or (@label), which pandoc reads as an example list; write [@label] there')
    end
  end })
  local m = min_header_level(d.blocks)
  -- documents: the top heading level becomes h2 (h1 is the title); nodes: h3 (h2 is the node title)
  local top = kind == 'node' and 3 or 2
  local ctx = { level = 0, counter = { n = 0 }, hshift = (m == 99) and 0 or (top - m) }
  -- Keep a colon-ended run-in with the word it introduces. Pandoc permits
  -- adjacent emphasis and text, so supply the same space in that case too.
  d = d:walk({ Inlines = function(xs)
    for i = #xs - 1, 1, -1 do
      if xs[i].t == 'Strong' and pandoc.utils.stringify(xs[i]):match(':$') then
        local gap = xs[i + 1].t == 'Space' or xs[i + 1].t == 'SoftBreak'
        local word = xs[i + (gap and 2 or 1)]
        if word and (word.t == 'Math' or (word.t == 'Str' and word.text:match('^[%w]'))) then
          local space = pandoc.Str(utf8.char(0xA0))
          if gap then xs[i + 1] = space else xs:insert(i + 1, space) end
        end
      end
    end
    return xs
  end })
  d.blocks = process_blocks(d.blocks, ctx)
  d = d:walk({ Cite = cite, Span = span, Link = link, Note = note })
  d = d:walk({ Math = math_inline, Code = code_scripts })

  local meta = d.meta
  local function mhtml(k)
    local v = meta[k]
    if not v then return nil end
    if pandoc.utils.type(v) == 'Inlines' then return inline_html(v) end
    if pandoc.utils.type(v) == 'Blocks' then return inline_html(pandoc.utils.blocks_to_inlines(v)) end
    return esc(pandoc.utils.stringify(v))
  end
  local function mstr(k) return meta[k] and pandoc.utils.stringify(meta[k]) or nil end
  local toc = {}
  for _, h in ipairs(headers) do
    table.insert(toc, { level = h.level, id = h.id, num = h.num, html = inline_html(h.content),
      text = pandoc.utils.stringify(h.content) })
  end
  local tg = {}
  for k, v in pairs(targets) do tg[k] = v end
  local info = {
    kind = kind, id = docid, prefix = prefix,
    title = mstr('title'), titleHtml = mhtml('title'),
    subtitle = mstr('subtitle'), subtitleHtml = mhtml('subtitle'),
    status = mstr('status'), statusNote = mhtml('status_note'), depends = mhtml('depends'),
    -- `toc: false` reaches Lua as the boolean false, which mstr would lose: kept as a string
    companion = mstr('companion'),
    restates = mstr('restates'),
    wantToc = (type(meta.toc) == 'boolean') and tostring(meta.toc) or mstr('toc'),
    doc = mstr('doc'), shorttitle = mstr('shorttitle'), docnumber = mstr('docnumber'),
    date = mstr('date'), version = mstr('version'),
    counts = { inline = inline_count, display = display_count, numbered = numbered_count, notes = note_count, figures = figno },
    toc = toc, warnings = warnings, targets = tg,
  }
  -- `--` may not appear inside an HTML comment
  local j = json(info):gsub('%-%-', '-\\u002d')
  table.insert(d.blocks, 1, rawb('<!--DOCMETA ' .. j .. '-->'))
  return d
end

return { { Pandoc = run } }
