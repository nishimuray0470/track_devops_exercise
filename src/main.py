def add(a, b, c=0):
  for x in (a, b, c):

    if not isinstance(x, (int, float)):
      return -1

    if x < 0 or x > 10:
      return -2
      
    return int(a + b) + int(c)
    
