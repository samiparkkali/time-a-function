# TimeAFunction

A tiny `@speed_calc_decorator` that times any function call and prints the
elapsed seconds. Demoed on a fast and a slow loop.

## Usage

```bash
python timer_decorator.py
```

```python
from timer_decorator import speed_calc_decorator

@speed_calc_decorator
def my_function():
    ...
```
