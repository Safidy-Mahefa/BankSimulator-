# 🏦 BankSimulator

## The Story Behind This Project

You know that feeling when you're learning something new and you want to make it *real*? That's what happened here.

I was diving deep into Python error handling, and honestly, reading about `try-except` blocks in documentation was putting me to sleep. I needed something tangible—something that would make me *feel* what happens when things go wrong in code.

So I built a banking system. Because if there's one place where errors matter, it's when you're dealing with money, right?

## What This Thing Does

This is a simple command-line banking application where you can:

- Create bank accounts (because everyone needs one)
- Deposit money (the good times)
- Withdraw money (reality check)
- Transfer between accounts (helping out a friend)
- Delete accounts (sometimes you gotta start fresh)

But here's the real magic: **everything that can go wrong, will be handled gracefully.**

Try to withdraw more money than you have? The system catches it. Try to transfer to the same account? Nope, not happening. Enter negative amounts? Nice try, but no.

## The Learning Journey

This project was my playground for understanding Python's exception handling. I didn't just want to catch generic exceptions—I wanted to create my own custom error types and handle them like a pro.

Here's what I learned:

### Custom Exceptions Are Powerful

Instead of relying on Python's built-in exceptions, I created my own:
- `AccountNotFoundError` - when someone asks for account #99 but there are only 3 accounts
- `InsufficientFundsError` - the classic "sorry, you're broke" scenario
- `NegativeAmountError` - because -100 dollars isn't a thing
- `NullAmountError` - zero transfers? Really?
- `SameAccountTransferError` - transferring money to yourself is just... sad
- `InvalidNameError` - names should be names, not "J0hn123"

### Error Flow Matters

The code follows a beautiful pattern:
1. User makes a request
2. System validates everything (IDs, amounts, logic)
3. If something's wrong, raise a specific error
4. Catch that error with grace
5. Tell the user what went wrong in plain language

No cryptic error messages. No crashes. Just smooth communication.

## Project Structure

```
banking-system/
│
├── main.py          # The command center - where users interact
├── bank.py          # Bank class - manages accounts and operations
├── account.py       # Account class - individual account logic
└── errors.py        # Custom exceptions - all the "oops" scenarios
```

## Running the Application

Just fire up your terminal:

```bash
python main.py
```

You'll see a menu with options 1-5 and 'q' to quit. Play around with it. Try to break it (you can't, I tested that).

## What I'm Proud Of

- **User-friendly error messages**: No tech jargon, just clear explanations
- **Bulletproof validation**: Try entering invalid data—the system handles it
- **Clean separation of concerns**: Each file has one job and does it well
- **Real-world simulation**: This mimics actual banking constraints

## Why This Matters

Error handling isn't sexy. It's not the feature that makes headlines. But it's the difference between software that frustrates users and software that guides them through mistakes.

Building this taught me that good error handling is an act of empathy. You're anticipating where people might stumble and catching them before they fall.

## Final Thoughts

This was a practice project—a way to make abstract concepts concrete. If you're learning Python and want to understand exception handling, fork this, break it, fix it, add features. That's how you really learn.

And hey, if you find a bug... well, I guess I need to practice more error handling. 😄

---

*Built with Python, caffeine, and a healthy respect for Murphy's Law.*
