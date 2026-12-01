# cribs.transposition

Guide 07, Transposition detective work: every transposition is a list of positions.

### Functions

| [`block_order`](#cribs.transposition.block_order)(n, order)      | The n positions, each block of them reordered the same way.    |
|-----------------------------------------------------------------------------|----------------------------------------------------------------|
| [`columnar_order`](#cribs.transposition.columnar_order)(n, keyword) | The n positions, read down the columns in the keyword's order. |
| [`contacts`](#cribs.transposition.contacts)(text)             | How many of the commonest English pairs text contains.         |
| [`key_order`](#cribs.transposition.key_order)(keyword)         | The order of a keyword's columns: TIGER gives [3, 2, 1, 4, 0]. |
| [`pick`](#cribs.transposition.pick)(text, order)          | text's letters, taken at the positions listed in order.        |
| [`rail_order`](#cribs.transposition.rail_order)(n, rails)       | The n positions, read rail by rail along a zigzag.             |
| [`unpick`](#cribs.transposition.unpick)(text, order)        | Undo pick: put each letter back where it was taken from.       |

### cribs.transposition.block_order(n, order)

The n positions, each block of them reordered the same way.

### cribs.transposition.columnar_order(n, keyword)

The n positions, read down the columns in the keyword’s order.

### cribs.transposition.contacts(text)

How many of the commonest English pairs text contains.

### cribs.transposition.key_order(keyword)

The order of a keyword’s columns: TIGER gives [3, 2, 1, 4, 0].

### cribs.transposition.pick(text, order)

text’s letters, taken at the positions listed in order.

### cribs.transposition.rail_order(n, rails)

The n positions, read rail by rail along a zigzag.

### cribs.transposition.unpick(text, order)

Undo pick: put each letter back where it was taken from.
