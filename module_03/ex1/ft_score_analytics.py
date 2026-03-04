import sys


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")
    try:
        argv = sys.argv
        args_len = len(argv)
        args_ints = []
        if args_len == 1:
            raise ValueError(
                "No scores provided. Usage: python3 "
                "ft_score_analytics.py <score1> <score2> ..."
            )
        for i in argv[1:]:
            args_ints.append(int(i))
        print(f"Scores processed: {args_ints}")
        print(f"Total players: {args_len - 1}")
        print(f"Total score: {sum(args_ints)}")
        print(f"Average score: {(sum(args_ints) / (args_len - 1)):.1f}")
        print(f"High score: {max(args_ints)}")
        print(f"Low score: {min(args_ints)}")
        print(f"Score range: {max(args_ints) - min(args_ints)}\n")
    except Exception as e:
        print(e)


if __name__ == '__main__':
    ft_score_analytics()
