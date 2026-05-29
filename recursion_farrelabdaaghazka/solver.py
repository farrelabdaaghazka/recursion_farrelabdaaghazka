class RecursionSolver:
    def power(self, base, exp):
        # BASE CASE
        if exp == 0:
            return 1
        # RECURSIVE CASE
        else:
            return base * self.power(base, exp - 1)

    def countdown(self, n):
        # BASE CASE
        if n < 0:
            return

        print(n)

        # RECURSIVE CASE
        self.countdown(n - 1)

    def is_palindrome(self, s):
        s = s.lower().replace(" ", "")

        # BASE CASE
        if len(s) <= 1:
            return True

        # RECURSIVE CASE
        if s[0] == s[-1]:
            return self.is_palindrome(s[1:-1])
        else:
            return False