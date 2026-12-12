class Solution:
    def maxWeight(self, pizzas: List[int]) -> int:
        # the goal is to make as many large pizzas count as possible

        # the first n//2 pizzas will go in the first half of the groups
        # the order of those doesn't matter
        # the second n // 2 pizzas will be in the second part of the groups

        # eat as many as you can of the biggest pizzas (n // 8 rounded up)
        # after that, eat every other pizza
        pizzas = sorted(pizzas)
        n = len(pizzas)
        turns = n // 4
        # print("Turns is  " + str(turns))
        eighth = math.ceil((n - 1) / 8)
        # print(eighth)

        highest = pizzas[n - eighth:]
        t = pizzas[(n // 2) - 1 + eighth:n - 1 - eighth]
        # print(t)
        middle = [0 if i % 2 == 0 else t[i] for i in range(len(t))]
        return sum(highest) + sum(middle)
