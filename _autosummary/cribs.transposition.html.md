# cribs.transposition

Guide 07, Transposition detective work: every transposition is a list of positions.

### Functions

| [`block_order`](#cribs.transposition.block_order)(n, order)      | The positions of an n-letter text, each block reordered the same way.            |
|-----------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| [`columnar_order`](#cribs.transposition.columnar_order)(n, keyword) | The positions of an n-letter text, read down the columns in the keyword's order. |
| [`contacts`](#cribs.transposition.contacts)(text)             | How many of the commonest English pairs text contains.                           |
| [`key_order`](#cribs.transposition.key_order)(keyword)         | The order a keyword numbers its columns: TIGER gives [3, 2, 1, 4, 0].            |
| [`pick`](#cribs.transposition.pick)(text, order)          | The letters of text, taken in the order of the positions in order.               |
| [`rail_order`](#cribs.transposition.rail_order)(n, rails)       | The positions of an n-letter text, read rail by rail along a zigzag.             |
| [`unpick`](#cribs.transposition.unpick)(text, order)        | Undo pick: put each letter back at the position it was taken from.               |

### cribs.transposition.block_order(n, order)

The positions of an n-letter text, each block reordered the same way.

### cribs.transposition.columnar_order(n, keyword)

The positions of an n-letter text, read down the columns in the keyword’s order.

### cribs.transposition.contacts(text)

How many of the commonest English pairs text contains.

### cribs.transposition.key_order(keyword)

The order a keyword numbers its columns: TIGER gives [3, 2, 1, 4, 0].

### cribs.transposition.pick(text, order)

The letters of text, taken in the order of the positions in order.

### cribs.transposition.rail_order(n, rails)

The positions of an n-letter text, read rail by rail along a zigzag.

### cribs.transposition.unpick(text, order)

Undo pick: put each letter back at the position it was taken from.
