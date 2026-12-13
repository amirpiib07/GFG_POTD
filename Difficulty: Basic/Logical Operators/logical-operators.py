x = input().strip().lower() == "true"
y = input().strip().lower() == "true"

# code here
p = x and y
q = x or y
r = not x
s = not y
print(f"{str(p).lower()} {str(q).lower()} {str(r).lower()} {str(s).lower()}",
      end="")
