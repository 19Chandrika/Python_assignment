# 19. Minimum Team Selection to Cover Required Skills You are given: 
# 1. A list of required technical skills for a project  
# 2. A list of N candidates, where each candidate possesses a subset of these skills  
# Your task is to select the smallest possible team (minimum number of candidates) such that all required skills are covered. 
# Return the indices of selected candidates (0-based indexing) forming the smallest team. 
def smallest_team(required_skills, candidates):

    n = len(required_skills)

    # Map each skill to a bit position
    skill_map = {
        skill: i for i, skill in enumerate(required_skills)
    }

    # Convert each candidate's skills into a bitmask
    masks = []

    for candidate in candidates:
        mask = 0

        for skill in candidate:
            if skill in skill_map:
                mask |= (1 << skill_map[skill])

        masks.append(mask)

    # All skills covered
    target = (1 << n) - 1

    # DP: mask -> selected candidate indices
    dp = {0: []}

    for i, mask in enumerate(masks):

        for state, team in list(dp.items()):

            new_state = state | mask

            if new_state not in dp or len(dp[new_state]) > len(team) + 1:
                dp[new_state] = team + [i]

    return dp[target]

required_skills = input().split()
N = int(input())
candidates = []
for i in range(N):
    candidates.append(input().split())

result = smallest_team(required_skills, candidates)
print(*result)