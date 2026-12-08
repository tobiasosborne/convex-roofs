# User messages in chronological order

## 1

Just was discussing minimising the energy over the set of separable states. for 2-qudit systems this is related to the quantum fisher info. Can you find a nice rigourous proof of this connection

## 2

ok so i was just talking with geza about generalising this to the free energy and thermal states. What happens when we minimise free energy over separable states

## 3

so following this chain of thought: can we use the marginal-free free energy as an thermal state entanglement witness, i.e., when the free energy drops below some threshold for some ham this means it is nec entangled

## 4

Ok so all of this is related to my fascination with the result that the Fisher info is an exact convex roof.. am I correct in understanding the sep constrained fixed marginal problem energy min as a proof of this

## 5

What about convex roofs of higher moments

## 6

My north star atm is to understand the class of all functions on pure states whose convex roof is calculable exactly like the fisher info. What features can you identify about thos class

## 7

Yes please do the rank 3 case in general, work out the full function space

## 8

Let's now go full speed. Our setting: convex hulls of functions on pure states of qudits. I am super interested in algorithms to calculate the value of a roof at a given point. I am happy with a convergence alg,  with accuracy certs.  I know worst case complexity is bad, but maybe average case behaviour is good.

Mathematically I am thinking functions on  cp^n is the natural setting. Perhaps the alg is a relaxation on space of prob densities measures on cp^n. Maybe a seesaw between this and its dual.  This suggests a wealth of opportunities 

## 9

I want a general alg

## 10

My guess is it is kind of like a diffusion model that refines to a delta measure on the pure states in optimal ensmble

## 11

I like this framing/formulation because we have super nice basis of functions on cp^n

## 12

Sounds good. One intuition i want to check-my guess was that we start with a smoothish initial dist and then as the alg passes it peaks around the pure states in the final 
Decomposition. So I presume extreme points of the hessian of the dist are good indicators of potential deconps

## 13

Ok test these ideas on a couple of more complicated exs

## 14

Coool. So here's the thing: the function space on cpn is basically indefinite fock space. What is the 2nd quantised interp of these algs

## 15

Dude that is what is am talking about! Now lets nail this: the entanglement of formation: how can we interpret its calculations in the 2nd quantised pic

## 16

So the many body bosonic rep and the convex hull morally ought to be related because the info theoretical origin is via many copies (bosons of partially entangled states) it is a large-N story for the local unitaries U(N). Novel is how locc turns into the bosonic side

## 17

i find the idea that we can relate these quantities and interpret them via a bosonic many body system quite delightful. I would love to have a full 2nd quantised dictionary back and from the quantum shannon theory side, i would love it if the convex hull calc has a many body story, that fluctuations around the minima also have an interp via standard large-N in QFT

## 18

can you plesae prepare a download package with contents of this session, including the earlier projective convex roof code
