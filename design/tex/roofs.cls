%% roofs.cls — the document class of the convex-roofs design package.
%% Every colour, size, measure and face comes from the generated token file
%% design/tokens/out/roofs-tokens-<direction>.tex (source: design/tokens/tokens.toml).
%% Engine: LuaLaTeX (fontspec + unicode-math). Build with design/bin/roofs-latex.
%%
%% Options
%%   journal | working | letter   page shape (default: working = A4 working page)
%%   house                        use the owner's installed proprietary faces when present
%%   direction=<name>             token set (default: the active direction)
%%   twocolumn                    two columns on the journal page
%%   draft                        passes to graphicx
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{roofs}[2026/12/08 convex-roofs design package]
\RequirePackage{iftex}
\ifluatex\else
  \ClassError{roofs}{roofs.cls needs LuaLaTeX}{Run design/bin/roofs-latex <file.tex> (lualatex).}
\fi
\RequirePackage{kvoptions}
\SetupKeyvalOptions{family=roofs,prefix=roofs@}
\DeclareStringOption[]{direction}
\DeclareStringOption[working]{page}
\DeclareBoolOption{house}
\DeclareBoolOption{twocol}
\DeclareVoidOption{journal}{\def\roofs@page{journal}}
\DeclareVoidOption{working}{\def\roofs@page{working}}
\DeclareVoidOption{letter}{\def\roofs@page{letter}}
\DeclareVoidOption{twocolumn}{\roofs@twocoltrue}
\DeclareDefaultOption{\PassOptionsToClass{\CurrentOption}{article}}
\ProcessKeyvalOptions*
\def\roofs@tmp{journal}\ifx\roofs@page\roofs@tmp
  \PassOptionsToClass{twoside}{article}\fi
\LoadClass[10pt]{article}

%% ------------------------------------------------------------------ tokens
\RequirePackage[dvipsnames,table]{xcolor}
\ifx\roofs@direction\@empty
  \InputIfFileExists{roofs-tokens.tex}{}{\ClassError{roofs}{roofs-tokens.tex not found}{Run design/tokens/build.py and build with design/bin/roofs-latex.}}
\else
  \InputIfFileExists{roofs-tokens-\roofs@direction.tex}{}{\ClassError{roofs}{no tokens for direction \roofs@direction}{See design/tokens/tokens.toml.}}
\fi
\newcommand\roofstok[1]{\csname roofstok@#1\endcsname}
\newcommand\roofs@font[1]{\csname roofsfont@#1\endcsname}
\newcommand\roofs@ifhas[3]{\ifcsname #1\endcsname #2\else #3\fi}
\def\roofs@pt#1{\roofstok{#1}pt}

%% ------------------------------------------------------------------ guards
%% Older preambles load these; they are superseded here and become no-ops.
\@namedef{ver@lmodern.sty}{9999/12/31}
\@namedef{ver@bm.sty}{9999/12/31}
\@namedef{ver@inputenc.sty}{9999/12/31}

%% ------------------------------------------------------------------ maths and fonts
\RequirePackage{amsmath,amssymb,amsthm}
\RequirePackage{fontspec}
\expandafter\xdef\csname opt@fontenc.sty\endcsname{T1,OT1,TU}% old preambles ask for T1: ignored
\RequirePackage[warnings-off={mathtools-colon,mathtools-overbracket}]{unicode-math}
\newcommand\bm[1]{\symbfit{#1}}
\def\roofs@f#1#2{\csname #1@#2\endcsname}
\def\roofs@setfaces#1{% #1 = roofsfont or roofshouse; values are plain strings, so \edef is safe
  \ifcsname #1@serif.main\endcsname
  \edef\roofs@x{\noexpand\setmainfont{\roofs@f{#1}{serif.main}}[ItalicFont=\roofs@f{#1}{serif.italic},
    BoldFont=\roofs@f{#1}{serif.bold},BoldItalicFont=\roofs@f{#1}{serif.bolditalic},\roofs@f{#1}{serif.features}]}\roofs@x
  \fi
  \ifcsname #1@sans.main\endcsname
  \edef\roofs@x{\noexpand\setsansfont{\roofs@f{#1}{sans.main}}[ItalicFont=\roofs@f{#1}{sans.italic},
    BoldFont=\roofs@f{#1}{sans.bold},BoldItalicFont=\roofs@f{#1}{sans.bolditalic},\roofs@f{#1}{sans.features}]}\roofs@x
  \fi
  \ifcsname #1@mono.main\endcsname
  \edef\roofs@x{\noexpand\setmonofont{\roofs@f{#1}{mono.main}}[ItalicFont=\roofs@f{#1}{mono.italic},
    BoldFont=\roofs@f{#1}{mono.bold},\roofs@f{#1}{mono.features}]}\roofs@x
  \fi
  \ifcsname #1@math.main\endcsname
  \edef\roofs@x{\noexpand\setmathfont{\roofs@f{#1}{math.main}}[\roofs@f{#1}{math.features}]}\roofs@x
  \fi
  % maths letters from the text face (for a text face with no maths companion)
  \ifcsname #1@math.letters_italic\endcsname
  \edef\roofs@x{\noexpand\setmathfont{\roofs@f{#1}{math.letters_italic}}[range=it/{latin,Latin},Scale=MatchLowercase]}\roofs@x
  \edef\roofs@x{\noexpand\setmathfont{\roofs@f{#1}{math.letters_upright}}[range={up/{latin,Latin,num}},Scale=MatchLowercase]}\roofs@x
  \fi}
\newif\ifroofs@househit \roofs@househitfalse
\ifroofs@house
  \ifcsname roofshouse@serif.main\endcsname
    \edef\roofs@x{\roofs@f{roofshouse}{serif.main}}\else
    \ifcsname roofshouse@sans.main\endcsname\edef\roofs@x{\roofs@f{roofshouse}{sans.main}}\fi\fi
  \ifcsname roofshouse@serif.main\endcsname\def\roofs@hashouse{1}\fi
  \ifcsname roofshouse@sans.main\endcsname\def\roofs@hashouse{1}\fi
  \ifdefined\roofs@hashouse
    \expandafter\IfFontExistsTF\expandafter{\roofs@x}
      {\roofs@househittrue}
      {\ClassWarningNoLine{roofs}{house faces not installed; using the free tier}}
  \else
    \ClassWarningNoLine{roofs}{this direction has no house tier; using the free tier}
  \fi
\fi
\roofs@setfaces{roofsfont}
\ifroofs@househit \roofs@setfaces{roofshouse}\fi
%% Labels and figures: the sans with tabular lining figures.
\edef\roofs@x{\noexpand\newfontfamily\noexpand\roofs@labelfont{\roofs@f{roofsfont}{sans.main}}[%
  BoldFont=\roofs@f{roofsfont}{sans.bold},Numbers={Lining,Monospaced},\roofs@f{roofsfont}{sans.features}]}\roofs@x
\newcommand\labelfont{\roofs@labelfont}
%% Small capitals: real ones where the face has them (smcp), else none faked.
\newcommand\roofs@caps[1]{\textsc{#1}}

%% ------------------------------------------------------------------ colour
\color{roofsInk}
\newcommand\inktwo{\color{roofsInk2}}
\newcommand\inkthree{\color{roofsInk3}}
\newcommand\accentink{\color{roofsAccent}}
\RequirePackage{pagecolor}
\def\roofs@tmp{true}\edef\roofs@tmpb{\roofstok{print.paper_tone}}
\ifx\roofs@tmpb\roofs@tmp \pagecolor{roofsPaper}\fi

%% ------------------------------------------------------------------ page
\RequirePackage{geometry}
\edef\roofs@pp{page.\roofs@page}
\geometry{
  paperwidth=\roofstok{\roofs@pp.paper_w},paperheight=\roofstok{\roofs@pp.paper_h},
  top=\roofstok{\roofs@pp.top},bottom=\roofstok{\roofs@pp.bottom},
  inner=\roofstok{\roofs@pp.inner},outer=\roofstok{\roofs@pp.outer},
  headheight=12pt,headsep=\roofstok{\roofs@pp.headsep},footskip=\roofstok{\roofs@pp.footskip},
  marginparwidth=\roofstok{\roofs@pp.margin_note},marginparsep=\roofstok{\roofs@pp.margin_sep},
  columnsep=\roofstok{\roofs@pp.column_sep}}
\ifroofs@twocol \twocolumn \fi

%% ------------------------------------------------------------------ type
\renewcommand\normalsize{\@setfontsize\normalsize{\roofs@pt{type.body_pt}}{\roofs@pt{type.lead_pt}}%
  \abovedisplayskip .75\baselineskip \@plus .25\baselineskip \@minus .25\baselineskip
  \belowdisplayskip \abovedisplayskip
  \abovedisplayshortskip .25\baselineskip \@plus .25\baselineskip
  \belowdisplayshortskip .5\baselineskip \@plus .25\baselineskip}
\renewcommand\small{\@setfontsize\small{\roofs@pt{type.small_pt}}{\roofs@pt{type.small_lead_pt}}%
  \abovedisplayskip .6\baselineskip \belowdisplayskip \abovedisplayskip}
\renewcommand\footnotesize{\@setfontsize\footnotesize{\roofs@pt{type.foot_pt}}{\roofs@pt{type.foot_lead_pt}}}
\renewcommand\scriptsize{\@setfontsize\scriptsize{\roofs@pt{type.micro_pt}}{\roofs@pt{type.micro_lead_pt}}}
\renewcommand\large{\@setfontsize\large{\roofs@pt{type.h2_pt}}{\roofs@pt{type.h2_lead_pt}}}
\renewcommand\Large{\@setfontsize\Large{\roofs@pt{type.h1_pt}}{\roofs@pt{type.h1_lead_pt}}}
\renewcommand\LARGE{\@setfontsize\LARGE{\roofs@pt{type.title_pt}}{\roofs@pt{type.title_lead_pt}}}
\normalsize
\setlength\parindent{\roofstok{print.parindent}}
\setlength\parskip{\roofstok{print.parskip}}
\frenchspacing
\clubpenalty=10000 \widowpenalty=10000 \displaywidowpenalty=10000
\RequirePackage[protrusion=true,expansion=true,tracking=true]{microtype}
\SetTracking{encoding=*,shape=sc}{\roofstok{print.sc_tracking}}
\newcommand\spacedcaps[1]{\textls[\roofstok{print.caps_tracking}]{\MakeUppercase{#1}}}
\RequirePackage{enumitem}
\setlist{itemsep=0pt,topsep=.5\baselineskip,parsep=0pt}
\setlist[enumerate]{leftmargin=\parindent,labelindent=0pt,align=left,widest=9}
\setlist[itemize]{leftmargin=\parindent,label={\inkthree\textendash}}
\setlist[description]{font=\roofs@term}
\edef\roofs@termstyle{\roofstok{print.term_style}}
\newcommand\roofs@term[1]{%
  \def\roofs@a{italic}\def\roofs@b{smallcaps}\def\roofs@c{sans}%
  \ifx\roofs@termstyle\roofs@a\normalfont\itshape #1%
  \else\ifx\roofs@termstyle\roofs@b\normalfont\scshape #1%
  \else\ifx\roofs@termstyle\roofs@c\normalfont\labelfont\bfseries #1%
  \else\normalfont\bfseries #1\fi\fi\fi}
\renewcommand*\descriptionlabel[1]{\hspace\labelsep\roofs@term{#1}}

%% ------------------------------------------------------------------ headings
%% Three styles, chosen by the token print.section_style:
%%  centered-smallcaps  the BSTJ 1948 head: "13. The Fundamental Theorem" in small capitals, centred
%%  sans-left           the series head: the sans, flush left, number set apart in the accent
%%  hanging             the number hangs in the left margin in the accent; the title in the serif
\setcounter{secnumdepth}{2}
\setcounter{tocdepth}{2}
\edef\roofs@sectionstyle{\roofstok{print.section_style}}
\def\roofs@style@centeredsc{centered-smallcaps}
\def\roofs@style@sansleft{sans-left}
\def\roofs@style@hanging{hanging}
\renewcommand\@seccntformat[1]{\csname roofs@cnt@\roofs@sectionstyle\endcsname{\csname the#1\endcsname}}
\@namedef{roofs@cnt@centered-smallcaps}#1{#1.\enspace}
\@namedef{roofs@cnt@sans-left}#1{{\accentink #1}\quad}
\@namedef{roofs@cnt@hanging}#1{\llap{{\labelfont\accentink #1}\hskip 1em}}
\renewcommand\section{\@startsection{section}{1}{\z@}%
  {-1.5\baselineskip \@plus -.5\baselineskip \@minus -.2\baselineskip}%
  {.75\baselineskip}{\roofs@sectionfont}}
\renewcommand\subsection{\@startsection{subsection}{2}{\z@}%
  {-1\baselineskip \@plus -.25\baselineskip}{.4\baselineskip}{\roofs@subsectionfont}}
\renewcommand\subsubsection{\@startsection{subsubsection}{3}{\z@}%
  {.5\baselineskip}{-.5em}{\normalfont\itshape}}
\renewcommand\paragraph{\@startsection{paragraph}{4}{\z@}%
  {.5\baselineskip}{-.5em}{\normalfont\itshape}}
\def\roofs@sectionfont{%
  \ifx\roofs@sectionstyle\roofs@style@centeredsc
    \normalfont\normalsize\centering\scshape
  \else\ifx\roofs@sectionstyle\roofs@style@sansleft
    \normalfont\labelfont\large\bfseries\raggedright
  \else
    \normalfont\large\raggedright
  \fi\fi}
\def\roofs@subsectionfont{%
  \ifx\roofs@sectionstyle\roofs@style@sansleft
    \normalfont\labelfont\normalsize\bfseries\raggedright
  \else\ifx\roofs@sectionstyle\roofs@style@centeredsc
    \normalfont\normalsize\itshape\centering
  \else
    \normalfont\normalsize\itshape\raggedright
  \fi\fi}

%% ------------------------------------------------------------------ running heads
\newcommand\shorttitle[1]{\gdef\roofs@shorttitle{#1}}
\def\roofs@shorttitle{}
\newcommand\journalname[1]{\gdef\roofs@journalname{#1}}
\def\roofs@journalname{Convex roofs}
\def\roofs@runfont{\normalfont\footnotesize\itshape}
\edef\roofs@runstyle{\roofstok{print.runhead_style}}
\def\roofs@style@italiccaps{italic-caps}
\newcommand\roofs@runtext[1]{%
  \ifx\roofs@runstyle\roofs@style@italiccaps
    {\normalfont\footnotesize\itshape\textls[\roofstok{print.caps_tracking}]{\MakeUppercase{#1}}}%
  \else
    {\labelfont\scriptsize\textls[\roofstok{print.caps_tracking}]{\MakeUppercase{#1}}}%
  \fi}
\newcommand\roofs@folio{{\normalfont\footnotesize\thepage}}
\def\ps@roofs{%
  \let\@oddfoot\@empty\let\@evenfoot\@empty
  \def\@evenhead{\roofs@folio\hfil\roofs@runtext{\roofs@journalname}\hfil\hphantom{\roofs@folio}}%
  \def\@oddhead{\hphantom{\roofs@folio}\hfil\roofs@runtext{\rightmark}\hfil\roofs@folio}%
  \let\@mkboth\markboth
  % the recto carries the \shorttitle when one is given (DESIGN §5); otherwise the section title
  \def\sectionmark##1{\ifx\roofs@shorttitle\@empty\markright{##1}\fi}%
}
\def\ps@roofsplain{\let\@oddhead\@empty\let\@evenhead\@empty
  \def\@oddfoot{\hfil\roofs@folio\hfil}\let\@evenfoot\@oddfoot}
\pagestyle{roofs}
\AtBeginDocument{\markright{\roofs@shorttitle}}

%% ------------------------------------------------------------------ title block
\newcommand\subtitle[1]{\gdef\roofs@subtitle{#1}}\def\roofs@subtitle{}
\newcommand\docstatus[1]{\gdef\roofs@docstatus{#1}}\def\roofs@docstatus{}
\newcommand\masthead[1]{\gdef\roofs@masthead{#1}}\def\roofs@masthead{}
\renewcommand\maketitle{\par
  \begingroup
  \thispagestyle{roofsplain}%
  \ifx\roofs@masthead\@empty\else
    \noindent\roofs@runtext{\roofs@masthead}\par
    \vskip .35\baselineskip{\color{roofsRule}\hrule height \roofstok{rule.hair}}\vskip\baselineskip
  \fi
  \roofs@titleblock
  \par\endgroup
  \global\let\maketitle\relax}
\edef\roofs@titlestyle{\roofstok{print.title_style}}
\def\roofs@style@journal{journal}
\def\roofs@style@series{series}
\RequirePackage{tikz}
%% journal: the BSTJ opening page: a masthead in the display serif over a ruled volume line,
%% then the title in bold, the byline in small capitals, centred.
\def\roofs@title@journal{%
  \begin{center}
  {\fontsize{\roofstok{type.title_pt}}{\roofstok{type.title_lead_pt}}\selectfont\roofs@journalname\par}%
  \vskip .45\baselineskip
  {\small\itshape\noindent\hbox to \linewidth{\roofs@vol\hfil\@date\hfil\roofs@docno}\par}%
  \vskip .2\baselineskip{\color{roofsInk}\rule{3em}{\roofstok{rule.light}}}\par
  \vskip 1.1\baselineskip
  {\large\bfseries\@title\par}%
  \ifx\roofs@subtitle\@empty\else\vskip .25\baselineskip{\normalsize\itshape\roofs@subtitle\par}\fi
  \ifx\@author\@empty\else\vskip .6\baselineskip{\small By \textsc{\@author}\par}\fi
  \ifx\roofs@docstatus\@empty\else\vskip .5\baselineskip{\footnotesize\inktwo\roofs@docstatus\par}\fi
  \end{center}\vskip .6\baselineskip}
%% series: a field of the series colour across the head of the first page, carrying the series
%% identifier in a black box and the date; the title below in the sans, flush left.
\def\roofs@title@series{%
  \noindent\begin{tikzpicture}[remember picture,overlay]
    \fill[roofsField] (current page.north west) rectangle ([yshift=-\roofstok{page.\roofs@page.top}+6pt]current page.north east);
    \node[anchor=south west,inner sep=0pt,text=roofsTrace,font=\labelfont\footnotesize]
      at ([xshift=\roofstok{page.\roofs@page.inner},yshift=-\roofstok{page.\roofs@page.top}+14pt]current page.north west)
      {\textls[\roofstok{print.caps_tracking}]{\MakeUppercase{\roofs@journalname}}\quad\@date};
    \node[anchor=south east,inner sep=3pt,fill=roofsInk,text=roofsPaper,font=\labelfont\footnotesize\bfseries]
      at ([xshift=-\roofstok{page.\roofs@page.outer},yshift=-\roofstok{page.\roofs@page.top}+12pt]current page.north east)
      {\roofs@docno};
  \end{tikzpicture}%
  {\raggedright\labelfont\bfseries
   \fontsize{\roofstok{type.title_pt}}{\roofstok{type.title_lead_pt}}\selectfont\@title\par}%
  \ifx\roofs@subtitle\@empty\else\vskip .5\baselineskip{\raggedright\large\roofs@subtitle\par}\fi
  \vskip .9\baselineskip
  {\labelfont\footnotesize\raggedright
    \ifx\@author\@empty\else\@author\par\fi
    \ifx\roofs@docstatus\@empty\else{\accentink\roofs@docstatus}\par\fi}%
  \vskip .5\baselineskip{\color{roofsInk}\hrule height \roofstok{rule.heavy}}\vskip 1.4\baselineskip}
%% layers: two translucent planes (field colours) behind the title, offset as panes of glass, and
%% one constant-weight right-angled line in the accent; title in the serif, ragged right.
\def\roofs@title@layers{%
  \noindent\begin{minipage}[t][\roofstok{print.title_block_h}][t]{\linewidth}%
  \begin{tikzpicture}[remember picture,overlay,x=1mm,y=1mm]
    \coordinate (o) at ([xshift=\roofstok{page.\roofs@page.inner},yshift=-\roofstok{page.\roofs@page.top}]current page.north west);
    \fill[roofsField,opacity=.13] ([xshift=-7mm,yshift=9mm]o) rectangle ++(92,-33);
    \fill[roofsField2,opacity=.22] ([xshift=34mm,yshift=-6mm]o) rectangle ++(84,-31);
    \draw[roofsAccent,line width=1.4pt,line cap=butt] ([xshift=-7mm,yshift=-18mm]o) -- ++(0,-24) -- ++(30,0);
  \end{tikzpicture}%
  \vspace*{2mm}%
  {\raggedright\fontsize{\roofstok{type.title_pt}}{\roofstok{type.title_lead_pt}}\selectfont\@title\par}%
  \ifx\roofs@subtitle\@empty\else\vskip .45\baselineskip{\raggedright\large\itshape\roofs@subtitle\par}\fi
  \vskip 1.2\baselineskip
  {\labelfont\footnotesize\raggedright\hspace*{0mm}%
    \textls[\roofstok{print.caps_tracking}]{\MakeUppercase{\roofs@journalname}}\quad\roofs@docno\quad\@date\par
    \ifx\@author\@empty\else\@author\par\fi
    \ifx\roofs@docstatus\@empty\else{\inktwo\roofs@docstatus}\par\fi}%
  \end{minipage}\par\vskip\baselineskip}
\def\roofs@titleblock{\csname roofs@title@\roofs@titlestyle\endcsname}
\newcommand\docnumber[1]{\gdef\roofs@docno{#1}}\def\roofs@docno{}
\newcommand\volumeline[1]{\gdef\roofs@vol{#1}}\def\roofs@vol{}
\renewenvironment{abstract}{\par\small\list{}{\leftmargin 2\parindent\rightmargin\leftmargin}\item\relax
  {\scshape Abstract.}\enspace\ignorespaces}{\endlist\vskip .5\baselineskip}

%% ------------------------------------------------------------------ theorems
%% Statement bodies are roman (the BSTJ sets "Theorem 2:" in italic and the claim in roman);
%% the label style comes from print.theorem_label.
\edef\roofs@thmlabel{\roofstok{print.theorem_label}}
\def\roofs@thmhead@italic{\itshape}
\def\roofs@thmhead@sans{\labelfont\bfseries}
\def\roofs@thmhead@smallcaps{\scshape}
\newtheoremstyle{roofsstatement}{.6\baselineskip}{.6\baselineskip}{\normalfont}{}%
  {\csname roofs@thmhead@\roofs@thmlabel\endcsname}{.}{.5em}{}
\newtheoremstyle{roofsremark}{.5\baselineskip}{.5\baselineskip}{\normalfont}{}%
  {\itshape}{.}{.5em}{}
\theoremstyle{roofsstatement}
\newtheorem{theorem}{Theorem}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{conjecture}[theorem]{Conjecture}
%% statement / remark / definition are made by nodes/macros.tex with \newtheorem*;
%% the style current at that point is roofsstatement. Remarks are restyled at the end of the preamble.
\renewcommand\qedsymbol{{\inkthree\rule{.45em}{.45em}}}
\renewenvironment{proof}[1][\proofname]{\par\pushQED{\qed}\normalfont
  \topsep .5\baselineskip\relax
  \trivlist\item[\hskip\labelsep\scshape #1\@addpunct{.}]\ignorespaces}
  {\popQED\endtrivlist\@endpefalse}

%% ------------------------------------------------------------------ Lamport steps, hypotheses, node heads
%% nodes/macros.tex defines \step, \pf, \qedstep, \hyp, \usehyp, \nodehead with plain looks;
%% they are redefined here at the end of the preamble, after the document has \input them.
\newdimen\roofs@stepindent \roofs@stepindent=\roofstok{print.step_indent}
\newdimen\roofs@tagwidth   \roofs@tagwidth=\roofstok{print.step_tag}
\def\roofs@steplevel{1}
\newcommand\roofs@step[2]{%
  \if@inlabel\leavevmode\par\fi
  \par\leftskip\z@\addvspace{\roofstok{print.step_skip}}%
  \gdef\roofs@steplevel{#1}%
  \noindent
  \hangindent=\dimexpr\roofs@stepindent*(#1-1)+\roofs@tagwidth\relax\hangafter=1
  \hspace*{\dimexpr\roofs@stepindent*(#1-1)\relax}%
  \makebox[\roofs@tagwidth][l]{\roofs@steptag{#1}{#2}}\ignorespaces}
\newcommand\roofs@steptag[2]{{\normalfont\roofs@tagfont$\langle$#1$\rangle$#2.}}
\edef\roofs@tagfontname{\roofstok{print.step_tag_font}}\def\roofs@tagfont{\roofs@ifhas{roofstok@print.step_tag_font}{\csname roofs@tagfont@\roofstok{print.step_tag_font}\endcsname}{}}
\def\roofs@tagfont@roman{}
\def\roofs@tagfont@sans{\labelfont\small}
\def\roofs@tagfont@accent{\accentink}
\newcommand\roofs@pf{%
  \par\noindent\hangindent\z@\hangafter\@ne
  \leftskip=\dimexpr\roofs@stepindent*(\roofs@steplevel-1)+\roofs@tagwidth\relax
  {\roofs@pflabel}\enspace\ignorespaces}
\def\roofs@pflabel{\small\scshape\inktwo proof:}
\def\roofs@resetleftskip{\leftskip=\z@}
\newcommand\roofs@hyp[2]{\par\addvspace{.4\baselineskip}\noindent
  \hangindent=\roofs@tagwidth\hangafter=1
  \makebox[\roofs@tagwidth][l]{\roofs@hyptag{#1}}\ignorespaces #2\par}
\newcommand\roofs@hyptag[1]{{\normalfont\bfseries #1}}
\newcommand\roofs@usehyp[1]{{\normalfont\bfseries #1}}
\newcommand\roofs@nodehead[4]{%
  \clearpage
  \phantomsection\addcontentsline{toc}{section}{\texttt{#1}\enspace #2}%
  \markright{#1}%
  \noindent{\ttfamily\small\inktwo #1}\par
  \vskip .25\baselineskip
  \noindent{\roofs@nodetitlefont #2\par}%
  \vskip .5\baselineskip
  {\color{roofsRule}\hrule height \roofstok{rule.hair}}\vskip .35\baselineskip
  {\small\noindent\begin{tabular}{@{}l@{\enspace}p{\dimexpr\linewidth-6em\relax}@{}}
   \scshape status & \roofs@status{#3}\\
   \scshape depends on & \raggedright #4
  \end{tabular}\par}%
  \vskip .35\baselineskip{\color{roofsRule}\hrule height \roofstok{rule.hair}}%
  \vskip\baselineskip}
\def\roofs@nodetitlefont{\Large\raggedright
  \ifx\roofs@sectionstyle\roofs@style@sansleft\labelfont\bfseries\fi}
\newcommand\roofs@status[1]{{\labelfont\textls[60]{\MakeUppercase{#1}}}}
\AtEndPreamble{%
  \let\step\roofs@step
  \let\pf\roofs@pf
  \ifdefined\qedstep\else\newcommand\qedstep[1]{\step{#1}{\textsc{qed}}}\fi
  \let\hyp\roofs@hyp
  \let\usehyp\roofs@usehyp
  \let\nodehead\roofs@nodehead
  \ifdefined\remark
    \let\remark\relax\let\endremark\relax
    \theoremstyle{roofsremark}\newtheorem*{remark}{Remark}%
  \else
    \theoremstyle{roofsremark}\newtheorem*{remark}{Remark}%
  \fi
  \theoremstyle{roofsstatement}%
}
\RequirePackage{etoolbox}
%% a paragraph after a proof step returns to the full measure
\AddToHook{env/proof/end}{\par\leftskip\z@}
\pretocmd{\section}{\par\leftskip\z@}{}{}

%% ------------------------------------------------------------------ floats, captions, tables
\RequirePackage{graphicx,booktabs,array}
\RequirePackage{caption}
\edef\roofs@capstyle{\roofstok{print.caption_style}}
\def\roofs@style@centered{centered}
\DeclareCaptionLabelSeparator{emdash}{\textemdash}
\ifx\roofs@capstyle\roofs@style@centered
  \captionsetup{font={small},labelfont={},labelsep=emdash,justification=centering,singlelinecheck=true}
  \captionsetup[figure]{name=Fig.}
\else
  \DeclareCaptionFont{roofslabel}{\labelfont}
  \captionsetup{font={small},labelfont={roofslabel,bf},labelsep=quad,justification=raggedright,singlelinecheck=false}
\fi
\captionsetup[table]{position=top}
\setlength\heavyrulewidth{\roofstok{rule.heavy}}
\setlength\lightrulewidth{\roofstok{rule.hair}}
\setlength\cmidrulewidth{\roofstok{rule.hair}}

\arrayrulecolor{roofsInk}
\renewcommand\arraystretch{1.15}
\AtBeginEnvironment{tabular}{\small}
\AtBeginEnvironment{tabularx}{\small}
\setlength\abovecaptionskip{.5\baselineskip}
\setlength\belowcaptionskip{.5\baselineskip}
\setlength\floatsep{1\baselineskip \@plus .5\baselineskip}
\setlength\textfloatsep{1\baselineskip \@plus .5\baselineskip}
\setlength\intextsep{1\baselineskip \@plus .5\baselineskip}

%% ------------------------------------------------------------------ footnotes
\edef\roofs@tmpb{\roofstok{print.foot_rule}}\def\roofs@tmp{true}
\ifx\roofs@tmpb\roofs@tmp
  \renewcommand\footnoterule{\kern-3\p@{\color{roofsRule}\hrule width .25\columnwidth height \roofstok{rule.hair}}\kern2.6\p@}
\else
  \renewcommand\footnoterule{\kern-3\p@\hrule height\z@\kern2.6\p@}% BSTJ: no rule above footnotes
\fi
\renewcommand\@makefntext[1]{\parindent\z@\noindent\hb@xt@1em{\hss\@makefnmark}\hskip .3em #1}
\setlength{\skip\footins}{1.2\baselineskip \@plus .5\baselineskip}

%% ------------------------------------------------------------------ contents
\renewcommand\tableofcontents{%
  \section*{\contentsname}\@starttoc{toc}\par\vskip\baselineskip}
\renewcommand*\l@section[2]{\par\addvspace{.2\baselineskip}%
  \noindent\hangindent 2em\hangafter1 #1\nobreak\hfill{\labelfont\small #2}\par}
\renewcommand*\l@subsection[2]{\par\noindent\hspace*{2em}\hangindent 4em\hangafter1
  {\small #1}\nobreak\hfill{\labelfont\small #2}\par}
\renewcommand\numberline[1]{\makebox[2em][l]{#1}}

%% ------------------------------------------------------------------ links, misc
\RequirePackage[hidelinks,unicode]{hyperref}
\hypersetup{pdfcreator={roofs.cls, convex-roofs design package}}
\urlstyle{same}
\newcommand\colophon[1][]{\par\vfill\begin{center}\footnotesize\inktwo
  Set in \roofs@colophonfaces. Design: \texttt{design/} (\roofs@directionname).#1\end{center}}
\def\roofs@colophonfaces{\roofstok{print.colophon_faces}}
\endinput
