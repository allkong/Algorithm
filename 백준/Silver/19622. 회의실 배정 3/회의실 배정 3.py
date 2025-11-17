import sys
input = sys.stdin.readline

N = int(input())
K = [list(map(int, input().split())) for _ in range(N)]
K.sort()

dp = [0] * N
dp[0] = K[0][2]

for i in range(1, N):
  dp[i] = max(dp[i - 1], dp[i - 2] + K[i][2])

print(dp[-1])