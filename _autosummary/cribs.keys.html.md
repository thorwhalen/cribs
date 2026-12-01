# cribs.keys

Guide 03, Keys and brute force: the affine cipher, and trying every key.

### Functions

| [`affine`](#cribs.keys.affine)(text, a, b)         | The affine cipher: each letter x becomes a\*x + b, mod 26.          |
|-----------------------------------------------------------------------------|---------------------------------------------------------------------|
| [`affine_decrypt`](#cribs.keys.affine_decrypt)(text, a, b) | Undo affine(text, a, b): itself an affine cipher, with a's inverse. |
| [`affine_keys`](#cribs.keys.affine_keys)()              | All 312 affine keys (a, b): a must share no factor with 26.         |

### cribs.keys.affine(text, a, b)

The affine cipher: each letter x becomes a\*x + b, mod 26.

### cribs.keys.affine_decrypt(text, a, b)

Undo affine(text, a, b): itself an affine cipher, with a’s inverse.

### cribs.keys.affine_keys()

All 312 affine keys (a, b): a must share no factor with 26.
