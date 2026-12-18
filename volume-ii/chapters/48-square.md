# Who put the square there?

## Three answers for two lamps

Light two lamps with scores three and four. One meter reads seven, another five and a third four. Now double both scores. All three readings double.

![Three ways to combine three and four.](figures/why48.svg)

Try a second experiment. Replace the two scores by their sum and their difference. We now have seven and minus one. The first meter has gone from seven to eight. The third has gone from four to seven. What has happened to the square of the middle reading?

Repeat with a single unit lamp and its neighbor dark. Which meter shows the same gain in both experiments?

In Chapter 29 of Volume I we asked how the price of a list behaved when we made independent copies. This time we shall make no assumption about the price of a tensor product.

Set out eight lamps. We shall see how much we can learn simply by changing partners.

## Leave the dial unmarked

Put numbers a and b into a device. Out come a + b and a - b. There is no dividing wheel. We have scratched the old calibration off the casing.

![Two passes through the mixer return twice each input.](figures/mixer48.svg)

Take a norm N on a list of eight real entries. Rearranging the entries costs nothing. Pair the lamps and apply the device to all four pairs at once. Call this a round.

Suppose a round multiplies the reading of the whole list by a constant positive gain k independent of the input. We may choose the pairing by rearranging the lamps. Use the same ordered pairs twice.

Every lamp now shows twice its starting number. Any norm doubles when we double the whole list. On a nonzero input we can cancel the original reading.

> k² = 2.

Divide all the outputs of a round by √2. We now have a reversible operation preserving the unknown price. Call it a normalized round. The price of a single unit lamp fixes our unit at one.

## Why insist on a whole round?

On two lamps alone we have already been fooled. Let s be the larger absolute entry and t the smaller. The octagonal ruler from Volume I reads

> s + (√2 - 1)t.

It is a norm. Take the larger of the two weighted sums obtained by exchanging the weights. Each sum of weighted absolute values is a norm, and taking the larger preserves the triangle inequality.

![The octagonal meter agrees with the circle at the axes and diagonals.](figures/oct48.svg)

After one raw mixing the larger and smaller magnitudes are s + t and s - t. Substitute them. The octagonal reading has been multiplied by √2, just as the Euclidean one would be.

On (2, 1) it reads 1 + √2 instead of √5. A perfectly calibrated pair can still be wrong about a circle.

Our new demand concerns what happens to one reading of all eight lamps when we mix four pairs simultaneously. We have changed the experiment.

## A sign we never asked for

Take one pair in a normalized round. Interchange its two outputs. Leave the other three pairs alone. Apply the same normalized round again.

![Two raw rounds with an exchange. Divide the last pair by two for normalized rounds.](figures/sign48.svg)

The table uses raw rounds, so divide its last pair by two. For the chosen pair the sum of the swapped entries recovers a after the second division. The difference now gives -b. On every other pair the two rounds undo each other.

We can therefore reverse any one sign at no cost. We used only the ability to exchange positions and the gain rule for a whole round.

### Two kinds of arithmetic

We can check independently that a normalized round preserves the ordinary sum of squares. The mixed terms in the sum and difference cancel. So every move we have made preserves two readings, E for Euclidean length and N for the unknown norm.

We have no right yet to equate them. We shall use E to keep track of where the moves go. We shall use N to remember how much the starting point cost.

## Spread a single light

Number the lamps from one to eight. Begin with a one at the first lamp and zeros elsewhere. In the first round join neighbors. In the second join positions two apart within each block of four. In the third join the first half to the second.

![One, two, four and eight equal lit entries after successive normalized rounds.](figures/spread48.svg)

Always put the lower numbered lamp first. Each time a lit lamp meets a zero and gives equal outputs. Call the three-round operation U. It takes the first unit arrow e to the flat unit arrow v with every entry 1/√8.

We know how to undo U. Play the rounds in reverse order. Both directions preserve N and E.

What happens if we play backwards, change the sign of just the first entry, then play forwards again?

## A mirror facing a different way

Flipping the first sign removes twice the component along e. Write R for this mirror. To evaluate our new operation on an arrow x, first undo U. The first coordinate of the result is x · v.

Why? The operation U preserves Euclidean lengths and therefore dot products, by expanding the square of a sum. So the dot product of the backward image with e equals the dot product of x with Ue.

After the sign flip play U forwards. We have subtracted twice that component along v. Call the new mirror S.

> R(x) = x - 2(x · e)e,

> S(x) = x - 2(x · v)v.

Both mirrors preserve the unfamiliar ruler. One faces a single lamp, the other faces all eight equally.

In the plane spanned by e and v each is an ordinary reflection in a line. Every arrow perpendicular to that plane stays fixed. We can follow their product on a sheet of paper.

## Two reflections make a turn

Let u be zero at the first position and 1/√7 at each of the other seven. The arrows e and u are perpendicular unit arrows. Our flat arrow v has coordinates 1/√8 and √(7/8) in this plane.

Apply R first and S second. The first mirror takes e to -e. The second adds back twice the projection of e onto v.

![In the plane with horizontal axis e and vertical axis u, the image of e lies at negative three quarters and root seven over four.](figures/turn48.svg)

> SR(e) = (-3/4)e + (√7/4)u.

Two reflections preserve orientation in the plane. Their product is a turn. If its angle is θ, then cos θ is -3/4.

We have made one particular turn with our apparatus. Repeating a quarter turn would give us just four positions. How many positions does this turn give?

## A denominator that will not go away

Write c(j) for twice the cosine after j turns. The addition formulas give

> c(j + 1) = c(1)c(j) - c(j - 1).

Here c(0) = 2 and c(1) = -3/2. Multiply c(j) by two to the power j and call the result a(j). Clear the denominators in the recurrence.

> a(j + 1) = -3a(j) - 4a(j - 1).

![The first six numerators and the unreduced powers of two underneath them.](figures/odd48.svg)

### Result 48.1    The denominator of a rational cosine

Starting with 2 and -3, every numerator after the first is odd. The first term on the right preserves oddness and the second cannot change it. So every positive step leaves a power of two downstairs.

A return to e would give c(j) = 2. Impossible.

We wanted to know whether a geometrical motion ever closes. The inspector at the prime two has just answered us.

## Almost home is enough

Mark the first m + 1 positions starting with e. Divide the circle into m equal arcs, assigning each boundary to just one arc. Two marks share an arc.

Subtract their turn counts. We obtain a move less than one arc from home. It is not exactly home by page 1006. Use the inverse if necessary to make the small step go forwards.

![Two nearby positions give a short step. Repeating it comes within a step of a chosen mark.](figures/near48.svg)

Take that short step repeatedly until the next one would overshoot a desired angle. We have reached within one step of our mark. We can make the step as small as we like.

Every finite walk preserved N. So does the limiting turn. Indeed the change in N is at most the norm of the difference. By adding the separate coordinate changes this is at most the sum of their absolute values, since each unit lamp costs one.

We now have every angle in this one plane. There are still six directions outside it.

## Aim the mirror at the other lamps

Recall the arrow u with equal entries on the last seven lamps. Change the signs of any of those entries. Call the resulting unit arrow w. We can turn through every angle in the plane of e and w.

To do it, change the chosen signs, use the turn on page 1007 and change the signs back. The first lamp never changed sign in the preparations.

![Two sign lists differ in one position. Their dot products with the same list differ by twice the entry there, before normalization.](figures/aim48.svg)

Could a nonzero tail of seven entries be perpendicular to every one of these w arrows?

Try two sign lists differing only at a place where the tail has a nonzero entry. Subtract the dot products. We get twice that entry divided by √7, up to sign. They cannot both vanish.

So whenever any light remains away from the first lamp there is an available plane that can bring some of it home.

## The brightest first lamp

Start with an arbitrary list x. Among all lists we can reach, including limits, choose one with the largest possible first entry. Call it y.

There is such a list. Our moves preserve E, so no coordinate can grow without bound. Take a sequence approaching the supremum of the first entry and pass to a convergent subsequence. The limit still has the same readings E and N.

Suppose a tail lamp remains lit. Choose w as on page 1008. Let a be the first entry of y and let b = y · w. We have b different from zero.

Turn in the plane of e and w to put the entire projection along positive e. The first entry becomes

> √(a² + b²) > a.

The new list is still a limit of available lists. Approximate the turn and the input together. Euclidean errors in the input cannot grow under a turn.

This contradicts our choice of y. All the other lamps are dark. The first must read E(x), since its sign can be chosen positive. Its cost is E(x). Every step kept the original cost.

> N(x) = E(x).

## Does the ninth lamp spoil it?

Take a family of norms on finite lists. Allow rearrangement and padding by zeros. At every even length require a constant gain on mixing all pairs. Normalize a unit lamp to one.

On a longer even list choose eight positions. Plan the three rounds of page 1003 there, pairing the remaining positions among themselves in each round. Apply the inverse of this plan, flip the chosen first sign and replay the plan forwards, just as on page 1004.

The extra lamps return exactly to their starting values. The flip on the chosen lamp is itself available by page 1002. Thus the mirror and all the limiting turns work inside any chosen eight positions while leaving the rest alone.

Pad to an even length of at least eight. If any tail lamp is lit, choose eight positions including it and the first. The brightest-lamp proof works again. Remove the padding.

We have recovered the Euclidean norm on every finite real list. We did not assume a rule for multiplying tensor prices. We did demand that the mixer work in company. The octagon shows why a test on an isolated pair could not settle the question.

## Which assumption brought the circle back?

Volume I asked for multiplication on independent copies and a calibration on two lamps. Here we allowed a change of partners inside a longer list and demanded a fixed gain for a simultaneous round. We never took a tensor power of the input list.

Can we discard both demands and keep just the test on one isolated pair? The octagon on page 1001 agrees with every gain we measured there. It still gives the wrong answer on (2, 1).

On [page 971 (Chapter 46)](46-travel.md) the quadratic change in a price came from measuring a sloping side by Pythagoras. On [page 984 (Chapter 47)](47-errors.md) the research theorem had specified the Frobenius ruler. On [page 947 (Chapter 44)](44-rulers.md) clearing a denominator cost a square because capacity was defined with squared length.

In the present experiment, the square root of two came from doing an operation twice. The prime two kept a turn from closing. A limiting argument supplied the angles we had never asked for.

We have not identified a weakest common set of assumptions. We have two sufficient routes and a way of testing proposed shortcuts. The next experiment asks what happens when the prime inspector and the ordinary inspector have to agree on a single number.

## One experiment to take away

Put a matrix on the table. Its columns are integers. The sum of the squares of its four entries is 200. At each of the primes three, five and seven its columns become dependent after reduction.

Could the real columns be independent?

![An ordinary area bound and three divisibility demands approach the same determinant from opposite sides.](figures/primes48.svg)

The two squared column lengths add to 200. Their product is at most 10,000, so the area is at most 100. A nonzero integer determinant divisible by three, five and seven has absolute value at least 105.

Thus the real columns were dependent already. Two copies of the column (10, 0) show that the data themselves are possible.

The area bound and the three divisibility tests all concern the same determinant. What if each prime had supplied information about a different minor?

## When the inspectors miss each other

Give the matrix columns (3, 0) and (0, 5). The first column vanishes modulo three and the second vanishes modulo five. The determinant collects both facts. Its absolute value is fifteen.

On a larger array one minor may vanish at three and another at five. Unless we know that a common integer is divisible by both, we cannot multiply the demands and place fifteen under our favorite reading.

The six-chair ring supplies a second warning. At three it was silent on an entire five-lamp family. Before inferring a change in the board, we had to ask what was special about the drawing and the support.

### For a proposed application

Write down the object that both arguments measure. Specify where the lower bound comes from and where the upper bound comes from. Check the field, the normalization, the range of scales and the order of the quantifiers.

Two bounds can be correct and still pass one another in the dark. The next workshop asks you to make them meet.

## Workshop    /    Find the hidden calibration

### 1    A meter with a different gain

For a fixed p at least one take the pth root of the sum of the pth powers of the absolute entries. Compare the gains of the mixer on (1, 0) and (1, 1). When can they agree?

### 2    What goes wrong with four?

Spread a single lamp over four positions instead of eight. Compute the cosine of the turn made by the two mirrors. How many repetitions of this turn bring us home? What does this say about the proof?

### 3    How much can we bring home?

For a fixed tail choose the seven signs to agree with its nonzero entries. Give the resulting b on page 1009. Prove that a turn can transfer at least one seventh of the squared length of the tail to the first lamp in the eight-lamp experiment.

### 4    Find the missing angle

Two vectors have lengths three and four and their sum has length five under the family of meters on page 1010. Must their dot product vanish? Which part of the book licenses your calculation?

## Workshop    /    Make the bounds meet

### 5    Change the third prime

Replace seven in the matrix puzzle by six. Does the conclusion still follow if dependence modulo six is interpreted as determinant zero modulo six? Give an independent example with squared length exactly 200 or prove none exists.

### 6    A rank test with a price

Take the identity of size two with sites distance three apart. Supply one two-setting label. Give its weight, its Frobenius length, its two-copy wire reading and its capacity. Explain why four questions can return different kinds of numbers.

### 7    A line of your own

Place three sites at (0, 0), (2, 0) and (1, h). Supply one common bit. Find its geometric price and the cost of the two-edge construction through the third site. At what h do these agree?

### 8    An independent investigation

For an integer matrix with two columns and many rows, suppose its rank drops below two modulo every prime in a finite list of distinct primes. Find an ordinary squared length threshold forcing real dependence. Explain which measurements receive all the prime factors. Give a family showing that the scale of the threshold is attainable for some lists.

## Worked solutions    /    Find the hidden calibration

### 1    A meter with a different gain

The first gain is two raised to 1/p. The second is two divided by the first. Equality requires 1/p = 1 - 1/p, hence p = 2. The maximum meter gives gains one and two.

### 2    What goes wrong with four?

The component of the flat unit arrow along e is one half. The cosine is -1 + 2(1/2)² = -1/2. The turn is a third of a revolution in one direction or the other. Three steps return us home. This particular proof fails to supply all angles. That observation alone does not classify the four-entry meters.

### 3    How much can we bring home?

The dot product b is the sum of the seven absolute tail entries divided by √7. Its square is at least the sum of the seven squares divided by seven, since all mixed terms are nonnegative. After the turn the squared first entry increases by b². Repeating leaves at most six sevenths of the previous tail energy at each step.

### 4    Find the missing angle

Page 1010 identifies the meter on all finite real lists. Expand the square of the Euclidean length of the sum. Twice the dot product is 25 - 9 - 16 = 0. Until we identified the meter, the three readings alone did not license that expansion.

## Worked solutions    /    Make the bounds meet

### 5    Change the third prime

The common requirement is divisibility by thirty. Try two columns (10, 0) and (8, 6). Each has squared length one hundred. The determinant is sixty, a nonzero multiple of three, five and six. The factor three was counted twice in the tempting product.

### 6    A rank test with a price

The geometric weight is three. The Frobenius length is √2. The two-copy reading is two and the capacity is two. The determinant bounds the squared length below by two, attained at the identity. Moving one site changes only the first answer.

### 7    A line of your own

Each sloping edge has length √(1 + h²). The price is one plus this length. The indicated tree costs twice this length. Equality forces the sloping length to be one, so h is zero.

### 8    An independent investigation

Let Q be the product of the primes. Every two-row minor is divisible by Q. If the columns are independent some minor is nonzero. Its absolute value is at least Q and at most half the total squared length. Thus a squared length strictly below 2Q forces dependence. For Q = 5 use columns (1, 2) and (-2, 1), adding zero rows freely. For Q = 5 times 13 multiply the corresponding square matrices using (2, 3) and (-3, 2) for the second. The products are scaled turns. Their squared lengths attain 2Q.

## The meter with the label rubbed off

Put the two scores three and four in the top row of a board. Can we find a second row that makes the determinant minus twenty-five while spending only twenty-five more units of squared length?

Try (4, -3). We have drawn a square. Push the top sideways by a shear. Its area stays twenty-five. Its squared length rises. In Chapter 41, on page 870, we measured the excess by the failure of two rows to fit after a quarter turn. How much excess will we pay if we add the first row to the second?

![The same pair of lamps before and after mixing. Both outputs together determine both inputs.](figures/last48.svg)

The miss is the first row itself. Cover the drawing. Seven squared and one squared make fifty. The mixer doubled the squared length, so the shear cost twenty-five. The very operation that gave us the ruler has measured the failure of a square to stay square.

### Notes and sources    /    Derived here

[25] G. Aubrun and I. Nechita, The multiplicative property characterizes lp and Lp norms. For the argument using independent copies see Volume I, Chapter 29. The argument here instead assumes a common gain for simultaneous mixing.

Take the mixer away. Suppose all we can see is where a sliding pin comes to rest. Could we still recognize the ruler?
