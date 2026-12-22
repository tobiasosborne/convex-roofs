---
id: "bk-vertices"
title: "Inscribed discs, four vertices, and sticks"
status: "accepted"
depends: "The dictionary, The rebit. [rb-setup]{.node}, Statement 1. [rf-duality]{.node}, *Nearest point (a lemma)* and Statement 1(c). [rf-flat]{.node}, Statement 1. For comparison: [rb-shape]{.node}, Statements 1, 2 and 9; [rb-closed]{.node}, Statement 3; [rb-formation]{.node}, Statement 1; [rf-flat]{.node}, Statement 2."
source: "nodes/bk-vertices.md"
---

This node collects short proofs of facts that are mostly known. For real amplitudes a cost is a function on a circle, and an affine function below it is a disc inside a convex set. The best preparation is read off where the best disc touches. Between two neighbouring touching points the sum of the first and the third derivative of the cost has to turn from minus to plus. With a reflection this gives the chords of the entropy. The last section is about costs $|\psi^{\mathsf T}T\psi|$ and does not use the circle.

::: {.hyp #H1}

$f$ is a real continuous function on the circle of pure rebits, written as a function of the Bloch angle $\theta$ with period $2\pi$. Points of the plane are complex numbers, $p_\theta=e^{i\theta}$, and $p\cdot q=\operatorname{Re}(\bar p q)$. $R_f(m)$ is the rebit roof at the Bloch number $m$, $|m|\le1$. An *affine* function is $y(p)=a+b\cdot p$ with $a$ real and $b$ complex, and $y(\theta)$ means $y(p_\theta)$. If $y\le f$ on the circle, the angles with $y=f$ are the *contacts* of $y$.

:::

::: {.statement title="Planes and contacts (a lemma)"}

Under [H1]{.usehyp} let $|m|<1$. Then $R_f(m)$ is the maximum of $y(m)$ over the affine $y\le f$. If $y$ attains it, a law of mean $m$ is optimal exactly when it gives the contacts of $y$ probability one.

:::

::: proof

::: {.step #s1}

If $y\le f$, then $y(m)\le R_f(m)$. If equality holds, the optimal laws are those carried by the contacts.

::: pf

For a law $\mu$ of mean $m$, $\int f\,d\mu-y(m)=\int(f-y)\,d\mu\ge0$. The integral of a nonnegative continuous function vanishes exactly when the function vanishes almost surely.

:::
:::

::: {.step #s2}

For every $h<R_f(m)$ there is an affine $y_h\le f$ with $y_h(m)=h$.

::: pf

The averages of the points $(p_\theta,f(\theta))$ of $\mathbb R^3$ form a compact convex set, and $R_f(m)$ is the lowest height in it above $m$ ([rb-setup]{.node}, Statement 1). So $(m,h)$ is not in the set. By the nearest point lemma of [rf-duality]{.node} there are $v\in\mathbb C$, $\sigma\in\mathbb R$ and $\delta>0$ with $v\cdot p+\sigma s\ge v\cdot m+\sigma h+\delta$ for all $(p,s)$ in the set. At $(m,R_f(m))$ this reads $\sigma(R_f(m)-h)\ge\delta$, so $\sigma>0$. Put $y_h(p)=h+v\cdot(m-p)/\sigma$.

:::
:::

::: {.step .qed}

::: pf

Write $y_h=a_h+b_h\cdot p$. Its largest value on the circle is $a_h+|b_h|\le\max f$. Subtract $a_h+b_h\cdot m=h$ to get $|b_h|(1-|m|)\le\max f-h$. So $a_h,b_h$ stay bounded as $h\to R_f(m)$. The limit along a convergent subsequence is an affine $y\le f$ with $y(m)=R_f(m)$. Step $\langle1\rangle1$ gives the rest.

:::
:::
:::

## The largest disc

For a real number $K$ put
$$
f_K=f+K,\qquad O=\{p\in\mathbb C:\ p\cdot p_\theta\le f_K(\theta)\ \text{for all }\theta\}.
$$
$O$ is closed, bounded and convex. We call it an oval if it is not empty. It may have corners, and it may be a segment or a point. The *support function* of $O$ is $\theta\mapsto\max_{p\in O}p\cdot p_\theta$. It says how far $O$ reaches in the direction $p_\theta$. The closed disc with centre $b$ and radius $a\ge0$ has support function $a+b\cdot p_\theta$. Radius zero is allowed. Of course $R_{f_K}=R_f+K$.

In part (b) below we need that $f+f''$ is bounded below by $-K$, in this sense:
$$
f_K(\theta+d)+f_K(\theta-d)\ \ge\ 2\cos d\ f_K(\theta)\qquad\text{for all }\theta\text{ and }0<d<\pi/2 .
$$ {#eq-three}
For $f$ with two continuous derivatives this says $f+f''+K\ge0$. (Let $D(d)$ be the left side minus the right side. If $f_K+f_K''\ge0$, then $D+D''\ge0$ and $D(0)=D'(0)=0$, so $D(d)=\int_0^d\sin(d-s)(D+D'')(s)\,ds\ge0$. Conversely $D(d)/d^2\to f_K+f_K''$ as $d\to0$.)


::: {.statement title="1. The roof is the largest inscribed disc"}

Assume [H1]{.usehyp}. (a) Let $|m|<1$ and $K\ge\dfrac{|m|}{1-|m|}(\max f-\min f)-\min f$. Then
$$
R_f(m)+K=\max\{a+b\cdot m:\ \text{the disc with centre $b$ and radius $a\ge0$ lies in }O\}.
$$ {#eq-disc}
In particular, for $K\ge-\min f$, the number $R_f(0)+K$ is the radius of the largest disc in $O$ (the inradius).

(b) For a given $K$, @eq-disc holds at every $m$ with $|m|\le1$ if and only if $K$ satisfies @eq-three. In that case $f_K$ is the support function of $O$.

:::

::: proof

::: {.step #p2-s1}

For $a\ge0$ the disc with centre $b$ and radius $a$ lies in $O$ exactly when $a+b\cdot p_\theta\le f_K(\theta)$ for all $\theta$. Hence the right side of @eq-disc is never larger than the left side.

::: pf

The largest value of $p\cdot p_\theta$ on the disc is $a+b\cdot p_\theta$. An affine function below $f_K$ on the circle is at most $R_{f_K}(m)$ at $m$, by averaging.

:::
:::

::: {.step #p2-s2}

Part (a) holds.

::: pf

By the lemma there is $y=a+b\cdot p\le f_K$ with $y(m)=R_{f_K}(m)$. By step $\langle1\rangle1$ it remains to see that $a\ge0$. As in the lemma, $|b|(1-|m|)\le\max f_K-y(m)\le\max f-\min f$. So $a=y(m)-b\cdot m\ge\min f+K-|m|\,|b|\ge0$ by the choice of $K$. At $m=0$ the maximum in @eq-disc is that of the radius.

:::
:::

::: {.step #p2-s3}

If @eq-disc holds at every $m$ with $|m|=1$, then $K$ satisfies @eq-three.

::: pf

A pure state has one preparation, so at $m=p_\theta$ the left side of @eq-disc is $f_K(\theta)$. The right side is a value $a+b\cdot p_\theta=p\cdot p_\theta$ with $p=b+a\,p_\theta\in O$. Since $p\in O$, $f_K(\theta\pm d)\ge p\cdot p_{\theta\pm d}$. Add the two and use $p_{\theta+d}+p_{\theta-d}=2\cos d\;p_\theta$.

:::
:::

::: {.step #p2-s4}

Let $K$ satisfy @eq-three. If $\alpha<\theta<\beta<\alpha+\pi$, then
$\sin(\beta-\alpha)f_K(\theta)\le\sin(\beta-\theta)f_K(\alpha)+\sin(\theta-\alpha)f_K(\beta)$.

::: pf

Let $l(\theta)=A\cos\theta+B\sin\theta$ agree with $f_K$ at $\alpha$ and $\beta$. It exists since $0<\beta-\alpha<\pi$, and it satisfies the claim with equality. So we must show $D=f_K-l\le0$ on $[\alpha,\beta]$. The function $D$ satisfies @eq-three, because $l$ satisfies it with equality. So does $w(\theta)=\cos(\theta-\frac{\alpha+\beta}2)$, with equality, and $w>0$ on $[\alpha,\beta]$. Suppose the maximum $M$ of $D/w$ on $[\alpha,\beta]$ is positive. Let $\theta_0$ be the smallest angle where it is attained. It is an interior point since $D(\alpha)=D(\beta)=0$. For small $d>0$ we get $D(\theta_0+d)+D(\theta_0-d)<M(w(\theta_0+d)+w(\theta_0-d))=2\cos d\,Mw(\theta_0)=2\cos d\,D(\theta_0)$, against @eq-three.

:::
:::

::: {.step #p2-s5}

Let $K$ satisfy @eq-three. Then $f_K$ is the support function of $O$. In particular $O$ is not empty.

::: pf

Put $H(sp_\theta)=s f_K(\theta)$ for $s\ge0$. This is a continuous function on the plane. Step $\langle1\rangle4$ says $H(u+v)\le H(u)+H(v)$ for $u=sp_\alpha$, $v=tp_\beta$ with $0<\beta-\alpha<\pi$, since $\sin(\beta-\alpha)p_\theta=\sin(\beta-\theta)p_\alpha+\sin(\theta-\alpha)p_\beta$. For parallel vectors it holds trivially and for opposite ones by continuity. Fix $\theta_0$. We look for $p=f_K(\theta_0)p_{\theta_0}+e\,ip_{\theta_0}$, $e$ real, in $O$. Then $p\cdot p_{\theta_0}=f_K(\theta_0)$, as wanted. The conditions $p\cdot p_{\theta_0+s}\le f_K(\theta_0+s)$ and $p\cdot p_{\theta_0-t}\le f_K(\theta_0-t)$ for $s,t\in(0,\pi)$ read
$$
\frac{f_K(\theta_0)\cos t-f_K(\theta_0-t)}{\sin t}\ \le\ e\ \le\ \frac{f_K(\theta_0+s)-f_K(\theta_0)\cos s}{\sin s}.
$$
The condition at $\theta_0+\pi$ is $H(p_{\theta_0})+H(-p_{\theta_0})\ge H(0)=0$, which holds. A number $e$ exists if every left side is at most every right side, that is, if
$\sin(s+t)f_K(\theta_0)\le\sin t\,f_K(\theta_0+s)+\sin s\,f_K(\theta_0-t)$. The right side is at least $H(\sin t\,p_{\theta_0+s}+\sin s\,p_{\theta_0-t})=H(\sin(s+t)p_{\theta_0})$. If $\sin(s+t)\ge0$ this equals the left side. If not, it is $|\sin(s+t)|H(-p_{\theta_0})\ge-|\sin(s+t)|H(p_{\theta_0})$, again the left side.

:::
:::

::: {.step .qed}

::: pf

Step $\langle1\rangle3$ is one direction of (b). For the other let $K$ satisfy @eq-three. At a pure state $p_\theta$, step $\langle1\rangle5$ gives a point $p\in O$, a disc of radius zero, with $p\cdot p_\theta=f_K(\theta)$, and step $\langle1\rangle1$ gives the bound. Let $|m|<1$ and let $y=a+b\cdot p$ be the best affine function of the lemma for $f_K$. If $a\ge0$, step $\langle1\rangle1$ finishes. Let $a<0$, and let $b'$ be the point of $O$ nearest to $b$. We claim $|b-b'|\le|a|$. Then the disc of radius zero at $b'$ gives $b'\cdot m\ge b\cdot m-|a|=y(m)$. By step $\langle1\rangle1$ this is then an equality, which is the claim. If the claim fails, put $p_\theta=(b-b')/|b-b'|$. By the nearest point lemma $p\cdot p_\theta\le b'\cdot p_\theta$ on $O$, so by step $\langle1\rangle5$ $f_K(\theta)=b'\cdot p_\theta=b\cdot p_\theta-|b-b'|<b\cdot p_\theta-|a|=y(\theta)$, against $y\le f_K$.

:::
:::
:::

**On the circle: $f=\cos2\theta$.** Here $f+f''=-3\cos2\theta$, so the smallest constant in (b) is $K=3$. By [rb-shape]{.node}, Statement 4, $R_f(m)=2z^2-1$ for $m=z+ix$. The best affine function at $m$ is the tangent $4z\operatorname{Re}p-2z^2-1$ of $2(\operatorname{Re}p)^2-1$. So the best disc in the oval with support function $3+\cos2\theta$ has centre $4z$ and radius $2-2z^2$. At $m=\frac12$ the centre is $2$ and the radius $\frac32$. The value is $\frac32+2\cdot\frac12=\frac52$, and $\frac52-3=-\frac12=2\cdot\frac14-1$. At $m=0$ the radius is $2=R_f(0)+3$, the inradius. The centres fill the segment from $-4$ to $4$, and at its ends, where $m=\pm1$, the radius is zero.

**One constant does not always suffice.** For $f=-|\sin\theta|$ no $K$ satisfies @eq-three. At $\theta=0$ it would say $-2\sin d\ge-2K(1-\cos d)$, which fails for small $d$. Part (a) still holds. At the centre $R_f(0)=-1$, attained at $\theta=\pm\pi/2$, and with $K=\frac32$ the inradius is $\frac12$. Near the pure state $\theta=0$ the same $K$ is too small: at $m=0.999$ the two sides of @eq-disc are $1.455$ and $1.117$ (numerical).

## Up and down

::: {.hyp #H2}

$f$ has one continuous derivative. There is a finite set $E$ of angles, possibly empty, such that $f$ has three continuous derivatives outside $E$, and $f''$ tends to $+\infty$ or to $-\infty$ at each point of $E$ (the same from both sides). Write $\Delta=f'''+f'$, defined outside $E$.

:::

The function $\Delta$ may vanish on whole arcs, so we fix the words. $\Delta$ *changes sign from minus to plus* in an open arc $(\alpha,\beta)$ if there are $\theta_1<\theta_2$ in it, outside $E$, with $\Delta(\theta_1)<0<\Delta(\theta_2)$. The *number of sign changes* around the circle is the largest $n$ for which there are $n$ points in circular order at which $\Delta$ is not zero and has alternating signs (the last and the first also differ, so $n$ is even). It is infinite if there is no largest $n$. If $\Delta$ has finitely many zeros and $E$ is empty, this is the usual count.

::: {.statement title="2. A vertex between neighbours, and four in all"}

Assume [H1]{.usehyp} and [H2]{.usehyp}, and let $y\le f$ be affine.

(a) Let $\alpha<\beta<\alpha+2\pi$ be two contacts of $y$. Either $f=y$ on all of $[\alpha,\beta]$, or $\Delta$ changes sign from minus to plus in $(\alpha,\beta)$. If there is no contact between $\alpha$ and $\beta$, the second case holds.

(b) If the contacts leave $n\ge2$ separate open arcs of the circle free, $\Delta$ has at least $2n$ sign changes.

(c) If $f$ is not affine, $\Delta$ has at least four sign changes.

:::

::: proof

::: {.step #p3-s1}

Put $t=\tan(\theta/2)$ for $-\pi<\theta<\pi$, and $\varphi(t)=(1+t^2)f(\theta)$. Outside $E$,
$$
\frac{d^3\varphi}{dt^3}=\frac{8}{(1+t^2)^2}\,\Delta(\theta).
$$ {#eq-chart}
For $f$ replaced by an affine function, $\varphi$ is a polynomial of degree at most two in $t$.

::: pf

This is the identity in [rb-shape]{.node}, Statement 3, step $\langle1\rangle2$. Proof: $(1+t^2)$ times $1,\cos\theta,\sin\theta$ is $1+t^2$, $1-t^2$, $2t$. So the left side vanishes for these three functions, and so does the right side. Since $d\theta/dt=2/(1+t^2)$, the coefficient of $f'''$ on the left is $(1+t^2)\cdot8/(1+t^2)^3$, as on the right. The difference of the two sides is therefore $A f''+Bf'+Cf$ with coefficients depending on $\theta$ only. It vanishes for $1,\cos\theta,\sin\theta$. The vectors $(f,f',f'')$ of these are $(1,0,0)$, $(\cos\theta,-\sin\theta,-\cos\theta)$, $(\sin\theta,\cos\theta,-\sin\theta)$, with determinant one. So $A=B=C=0$.

:::
:::

::: {.step #p3-s2}

If there is no contact between the contacts $\alpha$ and $\beta$, then $\Delta$ changes sign from minus to plus in $(\alpha,\beta)$.

::: pf

Rotate the circle so that $[\alpha,\beta]$ lies in $(-\pi,\pi)$. Affine functions stay affine and $\Delta$ is only shifted. Let $[t_0,t_1]$ be the image of $[\alpha,\beta]$ and $u(t)=(1+t^2)(f-y)$. Then $u>0$ on $(t_0,t_1)$. At both ends $u=0$ and $u'=0$, because $f-y$ has a minimum there. The function $u''$ is continuous with values in $[-\infty,\infty]$. It is infinite only at the finitely many exceptional points, those that come from $E$, because the factor of $f''$ in it is positive and $f,f'$ are continuous. Since $u'$ is continuous, it is the integral of $u''$. So $\int_{t_0}^{t_1}u''\,dt=0$. Since $u$ is not zero, $u''$ is not zero throughout, so $u''(s)<0$ for some $s$, which we take not exceptional.

At both ends $u''\ge0$, since $u\ge0$ and $u=u'=0$ there. Let $x_0<x_1<\dots<x_k$ be $t_0$, the exceptional points between $t_0$ and $s$, and $s$. Since $u''(x_0)\ge0>u''(x_k)$, there is an $i$ with $u''(x_{i-1})\ge0>u''(x_i)$. There is no exceptional point strictly between $x_{i-1}$ and $x_i$, and $u''$ is larger near the first than near the second. By the mean value theorem $u'''<0$ somewhere between them. In the same way $u'''>0$ somewhere in $(s,t_1)$. By @eq-chart $u'''=8\Delta/(1+t^2)^2$.

:::
:::

::: {.step #p3-s3}

(a) and (b) hold.

::: pf

If $f\ne y$ somewhere in $(\alpha,\beta)$, the largest open arc around that angle without contacts has two contacts of $[\alpha,\beta]$ as its ends. Step $\langle1\rangle2$ applies to this arc. For (b), each of the $n\ge2$ free arcs has two different contacts as its ends. In each there is a point with $\Delta<0$ and after it one with $\Delta>0$. The arcs are disjoint, so these $2n$ points in circular order have alternating signs. If there are infinitely many free arcs, this holds for every $n$.

:::
:::

::: {.step #p3-s4}

(c) holds.

::: pf

Let $y$ be the best affine function of the lemma at $m=0$ and $Z$ its set of contacts. An optimal law is carried by $Z$ and has mean $0$. So $Z$ does not lie in an arc of length less than $\pi$, since such an arc lies in a half-plane $p\cdot q>0$. As $f$ is not affine, $Z$ is not the circle. If $Z$ leaves two or more arcs free, (b) gives four sign changes.

Otherwise the free set is one arc $(\alpha,\beta)$, of length at most $\pi$, and $Z$ is the closed arc from $\beta$ round to $\alpha+2\pi$, on which $f=y$. Take $u$ on $[t_0,t_1]$ as in step $\langle1\rangle2$. On $Z$ the second derivative of $f$ is that of $y$ and bounded, so $\alpha,\beta\notin E$. By continuity from the side of $Z$, $u''(t_0)=u''(t_1)=0$. Arbitrarily close to $t_0$ there is a point $s_1>t_0$ with $u''(s_1)>0$. Otherwise $u'$ would be nonincreasing near $t_0$ and $u\le0$ there. In the same way there is a point $s_2<t_1$ close to $t_1$ with $u''(s_2)>0$. By step $\langle1\rangle2$ there is a point $s$ with $u''(s)<0$, and we may take $s_1<s<s_2$ with no exceptional point in $[t_0,s_1]$ or $[s_2,t_1]$. The mean value theorem gives a point with $u'''>0$ in $(t_0,s_1)$, one with $u'''<0$ in $(s_1,s)$, one with $u'''>0$ in $(s,s_2)$ and one with $u'''<0$ in $(s_2,t_1)$. In the two middle intervals exceptional points are handled as in step $\langle1\rangle2$. These are four alternating signs in circular order.

:::
:::

::: {.step .qed}

::: pf

Steps $\langle1\rangle3$ and $\langle1\rangle4$.

:::
:::
:::

**The name.** Let $E$ be empty and $f_K+f_K''>0$. Then the boundary of the oval $O$ is the curve $f_K(\theta)p_\theta+f_K'(\theta)\,ip_\theta$, whose derivative is $(f_K+f_K'')\,ip_\theta$. So $f_K+f_K''$ is its radius of curvature (the radius of the circle that fits the boundary best at the point) and $\Delta$ is the derivative of this radius. A place where $\Delta$ changes sign is called a vertex of the oval, and (c) is the four vertex theorem.

**On the circle: three costs.** For $f=\cos2\theta$, $\Delta=6\sin2\theta$. The contacts at the centre are $\pm\pi/2$. Going from $-\pi/2$ to $\pi/2$, $\Delta$ is negative and then positive, with the change at $0$. The other change from minus to plus is at $\pi$. There are four sign changes, so (c) is sharp. For $\cos3\theta$ the three contacts $\pi/3,\pi,5\pi/3$ give at least six by (b), and $\Delta=24\sin3\theta$ has six.

For $f=\max(0,\cos\theta)^4$, which has three continuous derivatives, the roof at the centre is $0$ and $y=0$. The contacts fill the half circle $[\pi/2,3\pi/2]$, on which $\Delta=0$. On the free arc $\Delta=12\sin\theta\cos\theta(5\cos^2\theta-2)$. Going from $-\pi/2$ to $\pi/2$ the signs are $+,-,+,-$. So there are four sign changes, one of which happens across the whole half circle. This is the case of the last paragraph of step $\langle1\rangle4$.

## The entropy from one derivative

::: {.statement title="3. The entropy has only horizontal chords"}

Let $S(\theta)=-p\ln p-(1-p)\ln(1-p)$ with $p=\cos^2(\theta/2)$, in nats, the entropy of the two outcomes of a $Z$ measurement on the pure rebit at angle $\theta$. It satisfies [H2]{.usehyp} with $E=\{0,\pi\}$, and
$$
S'''+S'=-\cot\theta .
$$
For $m=z+ix$ with $|m|<1$ the only optimal law is carried by the two points $\pm\sqrt{1-x^2}+ix$. So $R_S(m)$ is the value of $S$ at the pure states with the same $x$,
$$
R_S(m)=-q\ln q-(1-q)\ln(1-q),\qquad q=\tfrac12\bigl(1+\sqrt{1-x^2}\bigr).
$$

:::

This formula is not a result of this node. It is [rb-closed]{.node}, Statement 3, with the unique law, and [rb-formation]{.node}, Statement 1, where it is the entanglement of formation (both in bits, $f=S/\ln2$). Those proofs use Jensen's inequality for a function of $|x|$. This one uses only the sign of $\cot\theta$ and a reflection.

::: proof

::: {.step #p4-s1}

$S$ satisfies [H2]{.usehyp}, and $\Delta=-\cot\theta$.

::: pf

On $(0,\pi)$ put $B(\theta)=\ln\cot(\theta/2)$, so $B'=-1/\sin\theta$. Then $S'=\sin\theta\,B$, $S''=\cos\theta\,B-1$ and $S'''=-\sin\theta\,B-\cot\theta$. The sum of the first and the third is $-\cot\theta$. As $\theta\to0$, $S'\to0$, $B\to+\infty$ and $S''\to+\infty$. As $\theta\to\pi$, $S'\to0$, $B\to-\infty$, $\cos\theta\to-1$ and again $S''\to+\infty$. The function $S$ has period $\pi$, since $\theta\mapsto\theta+\pi$ exchanges $p$ and $1-p$. So the same holds on $(\pi,2\pi)$, and $S'$ is continuous on the circle. ($S'(0)=S'(\pi)=0$, because a continuous function whose derivative has a limit at a point is differentiable there with that value.)

:::
:::

::: {.step #p4-s2}

An affine $y\le S$ has at most two contacts. If it has two, $\pi/2$ lies strictly on one side of the chord between them and $3\pi/2$ strictly on the other.

::: pf

$-\cot\theta$ changes from minus to plus only at $\pi/2$ and $3\pi/2$. At $0$ and $\pi$ it jumps from $+\infty$ to $-\infty$. It does not vanish on any arc, so $S=y$ on no arc. By Statement 2(a) every open arc between two contacts, on either side, contains $\pi/2$ or $3\pi/2$. Three contacts would give three disjoint arcs. Two contacts give two, so each contains exactly one of these angles.

:::
:::

::: {.step #p4-s3}

At $m$ with $|m|<1$ there is exactly one optimal law, and it has two members.

::: pf

The lemma gives a best $y$, and every optimal law is carried by its contacts. One contact would make $m$ pure. So there are two, and the weights are fixed by $m$.

:::
:::

::: {.step .qed}

::: pf

Let $m_0=ix_0$, $|x_0|<1$. The reflection $\theta\mapsto\pi-\theta$, that is $z\mapsto-z$, preserves $S$ and $m_0$. By uniqueness the chord through $m_0$ is its own mirror image. So it either is perpendicular to the axis $z=0$ or lies in it. In the second case its ends would be $\pi/2$ and $3\pi/2$, which step $\langle1\rangle2$ excludes. So the ends are $\pm\sqrt{1-x_0^2}+ix_0$. They are contacts of one $y\le S$. Every $m=z+ix_0$ with $|m|<1$ lies on this chord, so by the lemma's first step the law on its ends with mean $m$ is optimal, and by step $\langle1\rangle3$ it is the only one. $S$ has the same value at both ends, where $\cos\theta=\pm\sqrt{1-x_0^2}$.

:::
:::
:::

**On the circle: a number.** Take $m=0.3+0.6i$. The ends are $\pm0.8+0.6i$, with weights $\frac12(1\pm\frac{0.3}{0.8})=0.6875$ and $0.3125$. There $q=0.9$, so $R_S(m)=0.32508$ nats $=0.46900$ bits. A linear program on 3600 angles gives $0.32508$ nats, larger by $1.2\cdot10^{-7}$.

**The infinite second derivative.** $S''$ is infinite at $0$ and $\pi$, so Statement 2 for three continuous derivatives would not cover the entropy. The proof covers it because it only uses that $S'$ is the integral of $S''$ and that $S''$ is continuous if $+\infty$ is allowed as a value. A jump of $f'$ is not covered: for $f=|\sin\theta|$ one has $\Delta=0$ outside $0,\pi$, and $f$ is not affine.

## Sticks

::: {.hyp #H3}

$\rho$ is a density matrix of rank $r$ on $\mathbb C^d$, and $T$ is a complex symmetric $d\times d$ matrix, $T^{\mathsf T}=T$. The cost of a unit vector is $c(\psi)=|\psi^{\mathsf T}T\psi|$, with the transpose and not the adjoint. Write $\rho=VV^\dagger$, where $V$ has $n\ge r$ columns. Let $s_1\ge s_2\ge\dots\ge s_n\ge0$ be the singular values of the symmetric matrix $V^{\mathsf T}TV$ (the sticks), and
$$
\kappa=\max(0,\ s_1-s_2-\dots-s_n).
$$

:::

A finite preparation is a list of vectors $\psi_j$, not normalised, with $\sum_j\psi_j\psi_j^\dagger=\rho$. The state $\psi_j/|\psi_j|$ has weight $|\psi_j|^2$. Its mean cost is $\sum_j|\psi_j^{\mathsf T}T\psi_j|$, because the length cancels. Zero vectors may be added or dropped.

::: {.statement title="4. How nearly the sticks close (Uhlmann 2000; Wootters 1998 for two qubits)"}

Assume [H3]{.usehyp}.

(a) $R_c(\rho)=\kappa$.

(b) There is a preparation by states that all have cost exactly $\kappa$. If $\kappa>0$ it can be chosen with $r$ states. So for every continuous, convex, nondecreasing $h$ on $[0,\max c]$ the cost $h(c)$ has roof $h(\kappa)$ at $\rho$.

(c) Let $\rho$ and $T$ be real and allow only real vectors. Then the least mean cost is $|\operatorname{tr}T\rho|$, and there is a preparation by $r$ real states that all have this cost.

:::

*The number of states.* If $\kappa=0$, more than $r$ states can be needed. For $T=I$ and $\rho=I/3$ on $\mathbb C^3$ the sticks are $\frac13,\frac13,\frac13$ and $\kappa=0$. A preparation with three states is an orthonormal basis $u_1,u_2,u_3$ with weights $\frac13$. If all costs are zero, the matrix $(u_j^{\mathsf T}u_k)$ is symmetric and unitary with zero diagonal. The product of its first two rows then has only one term, so one of the entries is zero, and in the same way for the other pairs of rows. This leaves a zero row, which is impossible. Audenaert, Verstraete and De Moor (Theorem 2, see below) have this for two qubits.

*This is known.* (a) is Uhlmann's Theorem 1 with Eq. (7) for unitary $T$, and Proposition 4.1 of his 2010 review for every $T$. For two qubits (a) and (b) are Wootters'. (c) for $T=Y\otimes Y$ is Eq. (2.22) of Caves, Fuchs and Rungta, with their text before it, and their argument works for every real symmetric $T$. The node gives only a short proof.

::: proof

::: {.step #p5-s1}

If $\sum_j\psi_j\psi_j^\dagger=\sum_kv_kv_k^\dagger$ for two lists of $N$ vectors, there is a unitary $N\times N$ matrix $W$ with $\psi_j=\sum_kW_{kj}v_k$. In particular the nonzero sticks depend only on $\rho$, and on $T$.

::: pf

Write the lists as matrices, $\Psi\Psi^\dagger=VV^\dagger$. The rows of $\Psi$ and of $V$ have the same inner products. So there is a unitary map of $\mathbb C^N$ that sends the rows of $V$ to those of $\Psi$, that is $\Psi=VW$. For another choice of $V$ pad both with zero columns to the same number. Then $V^{\mathsf T}TV$ changes to $W^{\mathsf T}V^{\mathsf T}TVW$, with the same singular values. Padding only adds zeros.

:::
:::

::: {.step #p5-s2}

We may choose $V$, with the same number $n$ of columns $w_1,\dots,w_n$, such that $w_j^{\mathsf T}Tw_k=s_k\delta_{jk}$.

::: pf

Let $A=V^{\mathsf T}TV$. We need a unitary $X$ with $X^{\mathsf T}AX=\operatorname{diag}(s_k)$ (the literature's Takagi form), and then replace $V$ by $VX$. The map $J v=\overline{Av}$ satisfies $J(zv)=\bar z\,Jv$ for numbers $z$, and $J^2=\bar AA=A^\dagger A$. Let $s>0$ be a singular value. On the eigenspace of $A^\dagger A$ to $s^2$ the map $J/s$ preserves lengths, conjugates inner products and has square one. For a nonzero $v$ there, $v+Jv/s$ is fixed by $J/s$, and if it is zero then $iv$ is fixed. So there is a fixed unit vector $x$, $\overline{Ax}=sx$. If $w$ is orthogonal to $x$, so is $Jw/s$, because $\langle x,Jw/s\rangle=\langle Jx/s,Jw/s\rangle=\overline{\langle x,w\rangle}$. By induction the eigenspace has an orthonormal basis of fixed vectors. For $s=0$ take any orthonormal basis of the kernel. The vectors $x_k$ together satisfy $Ax_k=s_k\overline{x_k}$, so $x_j^{\mathsf T}Ax_k=s_k\delta_{jk}$. They are the columns of $X$.

:::
:::

::: {.step #p5-s3}

No preparation costs less than $\kappa$.

::: pf

The least cost is attained by a finite preparation ([rf-duality]{.node}, Statement 1(c)). Pad it and the list $w_k$ with zero vectors to $N$ vectors each, with $s_k=0$ for the new ones. By step $\langle1\rangle1$, $\psi_j=\sum_kW_{kj}w_k$, so $\psi_j^{\mathsf T}T\psi_j=\sum_ks_kW_{kj}^2$, and
$$
\sum_j\Bigl|\sum_ks_kW_{kj}^2\Bigr|\ \ge\ \sum_j\Bigl(s_1|W_{1j}|^2-\sum_{k>1}s_k|W_{kj}|^2\Bigr)=s_1-\sum_{k>1}s_k ,
$$
because the rows of $W$ have length one. The cost is also nonnegative.

:::
:::

::: {.step #p5-s4}

There are angles $\phi_k$ with $\bigl|\sum_ks_ke^{i\phi_k}\bigr|=\kappa$.

::: pf

If $s_1\ge\sum_{k>1}s_k$, take $\phi_1=0$ and $\phi_k=\pi$ for $k>1$. Otherwise consider $\bigl|\sum_{k>1}s_ke^{i\phi_k}\bigr|$ as a function of the angles. All angles equal gives $\sum_{k>1}s_k>s_1$. If the terms are added one after the other, each with the sign opposite to that of the sum so far, the sum never exceeds $s_2\le s_1$ in modulus. By continuity some choice gives exactly $s_1$. Turn the first stick against it. The sum is zero.

:::
:::

::: {.step #p5-s5}

(a) holds, with the $2^n$ vectors $\psi_\epsilon=2^{-n/2}\sum_k\epsilon_ke^{i\phi_k/2}w_k$, $\epsilon_k=\pm1$.

::: pf

The mean of $\epsilon_j\epsilon_k$ over all signs is $\delta_{jk}$, so $\sum_\epsilon\psi_\epsilon\psi_\epsilon^\dagger=\sum_kw_kw_k^\dagger=\rho$. The signs square to one, so $\psi_\epsilon^{\mathsf T}T\psi_\epsilon=2^{-n}\sum_ks_ke^{i\phi_k}$ for every $\epsilon$. The mean cost is $\kappa$. Step $\langle1\rangle3$ is the lower bound.

:::
:::

::: {.step #p5-s6}

A real symmetric $n\times n$ matrix $M$ with $\operatorname{tr}M=0$ has an orthonormal basis $e_j$ of $\mathbb R^n$ with $e_j^{\mathsf T}Me_j=0$ for all $j$.

::: pf

For $n=1$, $M=0$. For $n\ge2$ the values $e^{\mathsf T}Me$ on an orthonormal basis have sum zero. So the form takes a value $\le0$ and a value $\ge0$ on the unit sphere, which is connected, and it vanishes at some $e_1$. Restricted to the vectors orthogonal to $e_1$ it again has trace zero. Induct.

:::
:::

::: {.step #p5-s7}

The preparations in (b) and (c) exist.

::: pf

*The case $\kappa=0$ of (b).* The vectors $\psi_\epsilon$ have $\psi_\epsilon^{\mathsf T}T\psi_\epsilon=0$. Drop those that are zero.

*The case $\kappa>0$ of (b).* Take $n=r$. Put $y_1=w_1$ and $y_k=iw_k$ for $k>1$, and let $Y$ be the matrix with these columns. Then $YY^\dagger=\rho$ and $Y^{\mathsf T}TY=D=\operatorname{diag}(s_1,-s_2,\dots,-s_r)$. The real symmetric matrix $M=D-\kappa\operatorname{Re}(Y^\dagger Y)$ has trace $\kappa-\kappa\operatorname{tr}\rho=0$. Let $e_j$ be the basis of step $\langle1\rangle6$ and $z_j=Ye_j$. Then $\sum_jz_jz_j^\dagger=YY^\dagger=\rho$, since the $e_j$ are real and orthonormal. Also $z_j^{\mathsf T}Tz_j=e_j^{\mathsf T}De_j$ and $|z_j|^2=e_j^{\mathsf T}\operatorname{Re}(Y^\dagger Y)e_j$, since the imaginary part of $Y^\dagger Y$ is antisymmetric. So $z_j^{\mathsf T}Tz_j=\kappa|z_j|^2$. The columns of $Y$ are linearly independent, so no $z_j$ is zero.

*(c).* Take $V=\sqrt\rho$ restricted to a real orthonormal eigenbasis of its support, a real matrix with $r$ independent columns, and $\tau=\operatorname{tr}T\rho$. Then $V^{\mathsf T}TV-\tau V^{\mathsf T}V$ is real symmetric with trace $\tau-\tau=0$. As before, the basis of step $\langle1\rangle6$ gives $r$ real vectors $z_j=Ve_j$ with $z_j^{\mathsf T}Tz_j=\tau|z_j|^2$. For the lower bound in (c), $\psi^{\mathsf T}T\psi=\operatorname{tr}(T\psi\psi^{\mathsf T})$ is linear in the projector. Its mean over any law is $\tau$, and the mean of the modulus is at least $|\tau|$.

:::
:::

::: {.step .qed}

::: pf

A state of rank $r$ is not a mixture of fewer than $r$ pure states, so $r$ is the least number. The roof of $h(c)$ follows from (a), the preparation in (b) and [rf-flat]{.node}, Statement 1.

:::
:::
:::

**Two qubits.** For $T=Y\otimes Y$ the cost is the concurrence, and $s_1,\dots,s_4$ are Wootters' numbers. (For $V=\sqrt\rho$ and $A=V^{\mathsf T}TV$ one has $A^\dagger A=\sqrt\rho\,\widetilde\rho\sqrt\rho$ with the spin flip $\widetilde\rho$ of [rf-flat]{.node}.) A pure state is a product exactly when its concurrence is zero. So a state of two qubits is separable exactly when its four sticks close to a polygon, $s_1\le s_2+s_3+s_4$. With $h$ the function $F$ of the dictionary, (b) gives $E_F(\rho)=F(\kappa)$. This is contained in [rf-flat]{.node}, Statement 2, which proves more: it gives the affine lower bound and all optimal laws.

**On the circle.** Take $T=X$. The cost of the pure rebit $\theta$ is $|\sin\theta|$. It is the concurrence of $\cos(\theta/2)|00\rangle+\sin(\theta/2)|11\rangle$. For $m=z+ix$ and $V=\sqrt\rho$ the matrix $\sqrt\rho X\sqrt\rho$ is real with trace $x$ and determinant $-(1-|m|^2)/4$. Its eigenvalues are $\frac12(x\pm\sqrt{1-z^2})$. The sticks are their moduli,
$$
s_{1,2}=\tfrac12\bigl(\sqrt{1-z^2}\pm|x|\bigr),\qquad s_1-s_2=|x| .
$$
Real vectors do not allow the phases $e^{i\phi_k}$. The two sticks lie on a line with the signs of the eigenvalues, which are opposite here. This is the best arrangement anyway, so the rebit roof and the roof over complex vectors are both $|x|$, as in [rb-formation]{.node}, Statement 1. For $T=I$ the signs are equal. The sticks are $\frac12(1\pm|m|)$, the complex roof is $|m|$ and the rebit roof is $1$.

*Numbers.* At $m=0.3+0.6i$ the sticks are $0.77697$ and $0.17697$, with difference $0.6$. The two different sign vectors of step $\langle1\rangle5$ have weights $0.6166$ and $0.3834$ and costs $0.4865$ and $0.7825$. The mean is $0.6$, but the costs are not equal. The preparation of step $\langle1\rangle7$ has weights $0.6875,0.3125$ and both costs $0.6$. It is the horizontal chord of Statement 3. For the cost $|\sin\theta|$ both preparations are optimal. For the entropy only the second is.

## Prior work

- **Statement 1.** That an affine function is a disc and that inclusion of convex sets is comparison of support functions is standard. We did not find the sentence that a convex roof on the circle is a largest inscribed disc in print in one web search.
- **Statement 2.** Ghomi, *Boundary torsion and convex caps of locally convex surfaces*, arXiv:1501.07626 (local copy `refs/ghomi-2015-boundary-torsion`). Lemma 2.2: for a partition of the circle into parts that do not separate one another, every free arc of a part contains a connected part, and the number $S$ of connected parts is at least $T+2$, with $T=\sum(\text{rank}-2)$ over the parts with three or more components. Corollary 2.4 applies this to the largest circles inside a closed curve. Every free arc of such a circle contains a point whose largest circle touches the curve in a connected set, and that circle is an osculating one. Eq. (7) counts the vertices, $V\ge2S\ge2(T+2)$. He credits (7) for convex curves to Bose (1932), its extension to simple closed curves to Haupt (1969), $S\ge2$ to H. Kneser (1922), the four vertices of convex curves to Mukhopadhyaya (1909) and of simple closed curves to A. Kneser (1912). He names Osserman (1985) for the relation between vertices and inscribed or circumscribed circles. We have not opened these older papers. By Statement 1, Statement 2 for the oval $O$ is contained in this, for one disc at a time. [rb-shape]{.node}, Statement 3, step $\langle1\rangle2$, has the argument of step $\langle1\rangle2$ above for trigonometric polynomials, and its Statement 2 has the count over all polygons. To [rb-shape]{.node} this node adds the treatment of arcs of contact and of points with infinite $f''$. Ghomi's count includes arcs of contact.
- **Four sign changes, other proofs.** Tabachnikov, *A four vertex theorem for frieze patterns?*, arXiv:1805.12065, Section 1, proves (c) in a few lines for smooth support functions; see the end of this node. Petrunin and Zamora Barrera, *Moon in a puddle and the four-vertex theorem*, arXiv:2107.08455, Key lemma and Theorem 2, obtain two osculating circles that support the curve from inside and two from outside, with largest circles inside the curve as the tool.
- **Statement 3.** The formula is that of the nodes named beside it.
- **Statement 4.** Uhlmann, *Fidelity and concurrence of conjugated states*, arXiv:quant-ph/9909060: Eq. (7), Theorem 1 with Eq. (11), and the proof in Eqs. (20)–(26), with the same phases; his signs are the rows of one Hadamard matrix, ours are all sign vectors. Corollary 3 gives an optimal preparation with at most $2^{k+1}$ members for $2^k<d\le2^{k+1}$. Uhlmann, *Roofs and Convexity*, arXiv:1108.3218, Proposition 4.1, Eq. (52), has general $T$. Wootters, arXiv:quant-ph/9709029: Eq. (10) for the value, Eqs. (12)–(13) for the diagonal form, the text after Eq. (18) for equal concurrence by successive rotations, Eqs. (19)–(22) for the lower bound, Eqs. (23)–(24) for $\kappa=0$. Caves, Fuchs and Rungta, arXiv:quant-ph/0009063, Eqs. (2.18)–(2.22), for real states. Audenaert, Verstraete and De Moor, arXiv:quant-ph/0006128, Section E, derive the two-qubit formula from a theorem of Thompson on the diagonal of a complex symmetric matrix, give the least number of states, and get equal concurrences from a trace, which is the route of step $\langle1\rangle7$. Step $\langle1\rangle6$ is a standard fact on matrices of trace zero.
- **A point in Uhlmann's text.** The sentence before his Corollary 4 says that the cost is constant on the pure states of an optimal preparation of his Section IV. As we read it, the vectors there have equal $|\langle\varphi|\Theta\varphi\rangle|$ but in general different lengths, so the normalised states have different costs, as in the numbers above. The same applies to Eq. (60) of the 2010 review. For the concurrence, (b) gives a preparation of every state by states of equal concurrence. We make no claim about his corollary beyond that.

::: check

**Checked how.** All numbers are floating point, seed 20261222. From the repository root, for `PART` $=0,1,2,3$:
`bin/light -- .venv/bin/python src/bk-vertices/discs.py PART`, and
`bin/light -- .venv/bin/python src/bk-vertices/sticks.py`.

- *Part 0.* @eq-chart is exact in computer algebra for the harmonics 0 to 5. $S'''+S'+\cot\theta$ is below $10^{-13}$ at three angles.
- *Part 1.* 20 random trigonometric polynomials of degree 2 to 6, three states each with $|m|\le0.9$, smallest $K$ in @eq-three. The roof (linear program over laws on 3600 angles) and the best disc with $a\ge0$ differ by at most $2\cdot10^{-9}$. The distance of the centre from the drawn boundary of $O$ and the radius differ by at most $3\cdot10^{-5}$ (grid). The worked values for $\cos2\theta$ and $-|\sin\theta|$ are reproduced to the grid error.
- *Part 2.* 200 random polynomials of degree 2 to 6. All 516 free arcs between neighbouring contacts contain a change from minus to plus. The number of sign changes was never below four or below $2n$, and both bounds were reached. The same test on 100 polynomials plus $\pm e|\sin(\theta-\theta_0)|^{3/2}$, whose second derivative is $\pm\infty$ at two angles, gave 201 free arcs and no failure.
- *Part 3.* 40 random states. The linear program and the entropy formula differ by at most $1.2\cdot10^{-6}$ nats.
- *Sticks.* 200 random pairs $(T,\rho)$ with $d\le6$, 160 with $\kappa>0$ and 40 where the sticks close. Every formula used in the steps $\langle1\rangle2$, $\langle1\rangle5$ and $\langle1\rangle7$ holds to $2\cdot10^{-13}$, and 20 random preparations of each state never cost less than $\kappa$. For 300 random two-qubit states the squares of the sticks are the eigenvalues of $\rho\widetilde\rho$ to $2\cdot10^{-15}$. Part (c) was checked only at the state of the worked example.

:::

## Is this the natural form?

*Discs.* For one state no condition on $f$ is needed, only a large constant. The condition @eq-three is exactly what makes one constant serve all states, pure ones included. So (a) and (b) are the two natural halves.

*Four sign changes.* If only (c) is wanted, and $f$ has three continuous derivatives, there is a shorter proof, given by Tabachnikov. Integrating by parts, $\int\Delta\,l\,d\theta=0$ for $l=1,\cos\theta,\sin\theta$. If $\Delta$ is not zero and has at most two sign changes, some affine $l$, not zero, has the same sign as $\Delta$ wherever $\Delta\ne0$, and then the integral is positive. So $\Delta$ has at least four sign changes or $f$ is affine. This proof does not say where the changes are, and roofs need (a), which does.

*The entropy.* The argument of Statement 3 works for every cost under [H2]{.usehyp} that is not affine on any arc and has exactly four sign changes: all optimal laws of mixed states are unique and have two members. The reflection is needed only to find the direction of the chords.

*Sticks.* The formula says how nearly rods of lengths $s_k$ close up. Squaring removes signs, so random signs give the right mean for nothing. It might be stated without $V$, for the map $\psi\mapsto\overline{T\psi}$, as Uhlmann does. The form with $V$ needs no square root of $\rho$.

## References fetched

- `refs/tabachnikov-2018-frieze-four-vertex-1805.12065/` (read: Section 1).
- `refs/petrunin-2021-moon-puddle-2107.08455/` (read: Key lemma, Theorem 2, and the text between them).

## Proposed dictionary entries

**Support function, oval.** The support function of a nonempty compact convex set $O$ in the plane is $\theta\mapsto\max_{p\in O}\operatorname{Re}(\bar p\,e^{i\theta})$. The witness $a+\operatorname{Re}(\bar b\,e^{i\theta})$ with $a\ge0$ is the support function of the disc with centre $b$ and radius $a$. Example: the constant $1$ belongs to the unit disc. ([bk-vertices]{.node})
