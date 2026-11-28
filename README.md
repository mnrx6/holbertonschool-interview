# Interview algorithm problems

Ten algorithm problems solved in Python and one in JavaScript, from the interview preparation track at Holberton School. Each problem has its own folder with one solution file, and most folders also have a README with the task statement.

## Features

| Problem | Solution | Approach |
|---|---|---|
| N Queens | [`nqueens/0-nqueens.py`](nqueens/0-nqueens.py) | Backtracking, row by row. Prints every solution as a list of `[row, col]` pairs. |
| Lockboxes | [`lockboxes/0-lockboxes.py`](lockboxes/0-lockboxes.py) | Graph traversal with a stack and a set of opened boxes. |
| Log parsing | [`log_parsing/0-stats.py`](log_parsing/0-stats.py) | Reads log lines from stdin, totals file sizes, counts 8 status codes, and prints stats every 10 lines and on Ctrl+C. |
| Making change | [`making_change/0-making_change.py`](making_change/0-making_change.py) | Bottom-up dynamic programming over every amount up to the total. Returns -1 if the total can't be made. |
| Minimum operations | [`minimum_operations/0-minoperations.py`](minimum_operations/0-minoperations.py) | The answer is the sum of the prime factors of n. |
| Pascal's triangle | [`pascal_triangle/0-pascal_triangle.py`](pascal_triangle/0-pascal_triangle.py) | Builds each row from the one above it. |
| Prime game | [`primegame/0-prime_game.py`](primegame/0-prime_game.py) | One Sieve of Eratosthenes up to the largest n, then a running count of primes. Each round's winner depends on whether that count is odd or even. |
| Rotate 2D matrix | [`rotate_2d_matrix/0-rotate_2d_matrix.py`](rotate_2d_matrix/0-rotate_2d_matrix.py) | Rotates 90 degrees clockwise in place, one ring at a time, swapping four cells at once. |
| UTF-8 validation | [`utf8_validation/0-validate_utf8.py`](utf8_validation/0-validate_utf8.py) | Bit shifts on each byte to read how many continuation bytes should follow. |
| Island perimeter | [`island_perimeter/0-island_perimeter.py`](island_perimeter/0-island_perimeter.py) | Adds 4 for each land cell and subtracts 2 for each land neighbor above or to the left. |
| Star Wars characters (JavaScript) | [`starwars_api/0-starwars_characters.js`](starwars_api/0-starwars_characters.js) | Fetches a film, then requests its characters one at a time so the names print in the film's order. |

## Tech stack

- Python 3, standard library only
- JavaScript on Node.js with the `request` package

## Getting started

### Prerequisites

- Python 3
- Node.js and npm, only for the Star Wars problem

### Installation

```bash
git clone https://github.com/mnrx6/holbertonschool-interview.git
cd holbertonschool-interview
npm install request   # only needed for starwars_api
```

### Run

Scripts that take command-line input run directly:

```bash
python3 nqueens/0-nqueens.py 4
```

```text
[[0, 1], [1, 3], [2, 0], [3, 2]]
[[0, 2], [1, 0], [2, 3], [3, 1]]
```

The log parser reads from stdin. Each line should end with a status code and a file size:

```bash
python3 log_parsing/0-stats.py < access.log
```

The other Python solutions are functions. The file names start with a digit, so import them with `__import__`:

```bash
cd making_change
python3 -c "makeChange = __import__('0-making_change').makeChange; print(makeChange([1, 2, 25], 37))"
```

```text
7
```

The Star Wars script takes a film ID:

```bash
node starwars_api/0-starwars_characters.js 3
```

## Project structure

```text
.
├── island_perimeter/
├── lockboxes/
├── log_parsing/
├── making_change/
├── minimum_operations/
├── nqueens/
├── pascal_triangle/
├── primegame/
├── rotate_2d_matrix/
├── starwars_api/
└── utf8_validation/
```

## Challenges and what I learned

- **Precompute once.** The prime game can have many rounds. Sieving once up to the largest number and keeping a running count of primes means each round is a single lookup.
- **Dynamic programming.** For making change, a greedy choice of the biggest coin fails for some coin sets. Building up the best answer for every amount from 0 to the total always finds the minimum.
- **In-place updates.** Rotating the matrix without a copy meant working out exactly which four cells trade places in each ring.
- **Edge cases.** UTF-8 validation keeps only the lowest 8 bits of each number, making change returns 0 for a total of 0 or less, and the log parser still prints its stats when it is stopped with Ctrl+C.

## Known limitations

- There are no tests in the repo.
- `utf8_validation/` has a `__pycache__` folder that was committed by mistake.
- The Star Wars script has no `package.json`, uses the `request` package (deprecated on npm), and depends on the `swapi-api.hbtn.io` API being online.
- The Star Wars requests run one after another, which is slower than running them in parallel. It keeps the names in order.

## Future improvements

- Add unit tests for each Python function.
- Add a `package.json` and switch the Star Wars script to the built-in `fetch`.
- Add a `.gitignore` for `__pycache__`.

## Author

Abdulrahman Alfahad ([@mnrx6](https://github.com/mnrx6))
