class Solution:
    def countSeniors(self, details: List[str]) -> int:
        senior_citizen = 0
        for i in range(len(details)):
            age = details[i][11:13]
            int_age = int(age)
            if int_age > 60:
                senior_citizen += 1
        return senior_citizen