# marlowe

Marlowe Cafe in Evanston keeps its stock count in one file, `data/stock.csv`: the item, how many are on the shelf and the level at which it should be reordered. The owner updates it by hand every Sunday night and the Monday order is placed from it.

Two weeks ago a typo left paper cups at minus twelve and the same syrup was listed twice, so the Monday order was wrong and the cafe ran out of cups on Tuesday. From now on every change to the stock file is audited. A negative count or an item listed twice is an error that fails the check, and an item below its reorder level is a warning that should be visible but must not fail it. Whoever pushed the change should see the audit on their commit without opening a log.
