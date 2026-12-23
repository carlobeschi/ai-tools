# How the stack assessment works

[Check your stack](https://carlobeschi.github.io/ai-tools/assess.html) · [Project overview](../README.md)

Pick one or more tools in each category. You can select a tool from the top ten, choose another listed tool where available, or type a name. The results mark your picks on the treemaps and show where your stack sits on a scale from niche to mainstream.

## From one tool to a whole stack

1. For each pick, use the number of distinct commenters who named it in the selected Hacker News setup threads (`hn_devs`). The leader is the tool with the most such mentions among the ten displayed for that category.
2. Calculate `sqrt(tool mentions / leader mentions)`. A tool with no mentions or outside the displayed top ten gets zero. A typed name that matches a displayed tool uses that tool’s value.
3. Average the picks within each category. Skip unanswered categories and “none”.
4. Average the remaining category scores, multiply by 100 and round to the nearest integer. If there are no picks, there is no score.

For example, a tool with a quarter of the leader’s mentions gets 0.5. If you also use the leader in that category, your category score is (0.5 + 1) / 2 = 0.75. If that’s your only answered category, the result is **75/100**.

Each answered category has equal weight. The result describes how closely your choices match this particular sample. A zero can simply mean the tool is missing from the top ten.

## Three numbers you might see

- **Tile share** divides the tool’s count by the sum of the displayed counts in that category. One person may mention several tools.
- **Stack score** compares your choices with the category leaders using the calculation above.
- **Composite score** is an alternative way to size the tiles. It combines multiple public signals. The original guide and later snapshots use different formulas, explained in the [methodology](methodology.md).

## Saving and sharing

The page saves your answers in your browser’s `localStorage`. The share link includes your picks in the URL fragment, as in [this example](https://carlobeschi.github.io/ai-tools/assess.html#terminal=Claude%20Code&editors=Zed). Anyone you send the link to can see those choices.

[Implementation](../assess.html) · [Test scenarios](development.md#testing)
