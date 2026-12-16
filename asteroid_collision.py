def asteroidCollision(asteroids):
    stack = []
    for i in asteroids:
        if i > 0:
            stack.append(i)
        else:
            while stack and stack[-1] > 0:
                if stack[-1] < -i:
                    stack.pop()
                    continue
                elif stack[-1] == -i:
                    stack.pop()
                break
            else:
                stack.append(i)

    return stack

print(asteroidCollision([3,5,-6,2,-1,4]))