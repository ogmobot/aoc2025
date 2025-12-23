Satisfied with a hard year's work, you sit down to have Christmas (Eve * 11) dinner with the elves. To your surprise, you spot [Eric Wastl](https://was.tl) sitting down to a delectable plate of fresh sushi! Unfortunately, due to [AoC++ budget cuts](https://adventofcode.com/2025/support), Eric realized he is only able to afford 12 out of the 25 pieces of sushi he normally eats! The elves direct Eric towards their large freezer full of Christmas treats.

The freezer is piled high with ice and frozen treats, It is impossible for Eric to find the sushi on his own, he will need directions relayed to him from the outside. The elves hand you a map of the freezer (your puzzle input). For example:

5E235774224
703S0000004
60434680503
4060007S602
20707055403
30008000004
44577420106
4S500000207
30408042207
20008000007
32468864466

on the map, a clear path is marked by '0', with impassable piles of other items denoted by other numbers. Eric begins at the entrance of the freezer (Denoted by 'E' on the map), and must walk onto and collect all available sushi pieces (Denoted by 'S' on the map) before returning back to the entrance of the freezer. It takes Eric 1 Second to travel 1 Tile in any of the 4 cardinal directions.

For the example input, first eric can 
-move to the sushi at (1,7), taking 27 seconds, 
-move to the sushi at (7,3), taking 22 seconds,
-move to the sushi at (3,1), taking 6 seconds,
move back to the entrance, taking 27 seconds.

Eric's sushi odyssey took a total of **82 seconds.**

Part 1 Solution: !>2906 seconds

**What is the minimum time required for Eric to collect the sushi and return to the entrance?**

#Part 2:

The elves release Eric into the freezer, and he immediately takes a ravenous leap over the walls of frozen goods to reach his fishy bounty. This completely changes how long it will take to collect the sushi!

Examining your map again, you realize each number on the map represents the *height* of the pallet at that tile. Eric is able to jump over 9 tile high walls, and it only takes him 1 second. However, Eric will then be out of energy and unable to jump for 25 seconds (he can still walk between empty tiles normally), and can only jump again on the 26th second. However, reaching and consuming a piece of sushi will completely refill his energy, and he can immediately jump again.

Each second, Eric can move in one of the 4 cardinal directions, or *Jump* in a direction over a 1 tile thick wall. Eric also has the incredible ability to Give Up and do absolutely nothing, where he will not move, but be 1 second closer to being able to jump again.

You also realize, that with each piece of sushi consumed, Eric becomes slightly *Heavier*. At first, Eric can jump over walls of height 9, but each piece of sushi consumed will reduce this by 1, until after 9 pieces of sushi, he can't jump at all.

Check your map again. **What is the minimum time required for SushiLusted Eric to collect the sushi and return to the entrance?**

Part 2 Solution: !>idk lol im still working on my solution :^)

[Original URI](https://rentry.co/aoc2025day14)
