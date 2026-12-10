"""Tiny LIS: length of the longest strictly increasing subsequence.

Method: patience sorting. `piles[i]` is the smallest possible tail of a
strictly increasing subsequence of length i+1 seen so far. For each x,
bisect_left finds the first pile whose tail is >= x and replaces it with
x; equal values therefore never extend a subsequence, which is exactly
what "strictly increasing" needs. The number of piles at the end is the
LIS length. O(N log N) time, O(N) memory. Input: T, then per case N and
N int32 values, all from stdin; output: one line per case.

Gate: no argv, no files, no network; empty input prints nothing, exit 0.
"""
import sys
from bisect import bisect_left


def lis_len(a):
    piles = []
    for x in a:
        # First pile tail >= x: x can extend every shorter subsequence
        # ending below x, but not one ending at x itself (strictness).
        i = bisect_left(piles, x)
        if i == len(piles):
            piles.append(x)
        else:
            piles[i] = x
    return len(piles)


def main():
    nums = list(map(int, sys.stdin.read().split()))
    if not nums:
        return
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        if pos >= len(nums):
            break
        n = nums[pos]
        pos += 1
        out.append(str(lis_len(nums[pos:pos + n])))
        pos += n
    if out:
        sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
