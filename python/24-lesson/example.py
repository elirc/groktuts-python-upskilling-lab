import cProfile
import pstats

def slow():
    return sum(i**2 for i in range(100_000))

cProfile.run('slow()', 'stats.prof')
p = pstats.Stats('stats.prof')
p.sort_stats('cumtime').print_stats(10)
