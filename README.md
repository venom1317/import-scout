# import-scout

Map imports in a Python source file without executing it. Pass a .py file directly. Reports line numbers by module root and separates relative imports. External candidates include local absolute imports. Dynamic imports are outside scope. Standard library classification follows the running Python version.

## Try it offline

Use Python 3.10+ with no dependencies. Save your input as UTF-8 and replace example.txt with its path.

~~~sh
python main.py example.txt
~~~

### Sample input

~~~
import sys, pathlib
from . import config
from pandas.core import frame
import pandas as pd
~~~

### Expected JSON

~~~json
{
  "standard": {
    "pathlib": [
      1
    ],
    "sys": [
      1
    ]
  },
  "candidates": {
    "pandas": [
      3,
      4
    ]
  },
  "relative": {
    ".": [
      2
    ]
  }
}
~~~

Import `analyze(text)` from main.py to use the same logic in a pipeline. Invalid input exits with status 2.

## Contributing

Run `python -m unittest -v`. Include a small anonymized failing example and a regression test with fixes. Keep private exports out of commits.

Released under CC0 1.0. See LICENSE.
