from collections import deque

def extend_rules(s: str) -> list[str]:
    """
    MIU rules:
    Rule 1: If string ends with 'I', append 'U' (e.g. MI -> MIU)
    Rule 2: Mx -> Mxx (e.g. MIU -> MIUIU)
    Rule 3: Replace 'III' with 'U'
    Rule 4: Drop 'UU'
    """
    results = []
    
    # Rule 1: End with I -> append U
    if s.endswith("I"):
        results.append(s + "U")
        
    # Rule 2: Mx -> Mxx
    if s.startswith("M"):
        x = s[1:]
        results.append("M" + x + x)
        
    # Rule 3: Replace III with U
    for i in range(len(s) - 2):
        if s[i:i+3] == "III":
            results.append(s[:i] + "U" + s[i+3:])
            
    # Rule 4: Drop UU
    for i in range(len(s) - 1):
        if s[i:i+2] == "UU":
            results.append(s[:i] + s[i+2:])
            
    return results


def breadth_first_dictionarysearch(goal_string: str, start_string: str = "MI", limit: int = 20000):
    agenda = deque([start_string])
    parents = {start_string: None}  # Key: child, Value: ancestor/parent
    visited = {start_string}
    
    expand_count = 0
    agenda_max_len = 1
    
    while agenda:
        agenda_max_len = max(agenda_max_len, len(agenda))
        current_state = agenda.popleft()
        
        if current_state == goal_string:
            path = []
            curr = goal_string
            while curr is not None:
                path.append(curr)
                curr = parents[curr]
            path.reverse()
            
            print(f"Number of Expansions: {expand_count}")
            print(f"Max Agenda: {agenda_max_len}")
            print(f"Solution Length: {len(path)}")
            print(f"Solution: {path}")
            return path, expand_count, agenda_max_len
        
        if expand_count >= limit:
            break
            
        expand_count += 1
        children = extend_rules(current_state)
        
        for child in children:
            if child not in visited:
                visited.add(child)
                parents[child] = current_state
                agenda.append(child)
                
        agenda_max_len = max(agenda_max_len, len(agenda))
        
    return None, expand_count, agenda_max_len


def estimate_steps(current: str, goal: str) -> int:

    if current == goal:
        return 0
    
    curr_i, curr_u = current.count('I'), current.count('U')
    goal_i, goal_u = goal.count('I'), goal.count('U')
    
    cost = abs(len(current) - len(goal)) // 2 + abs(curr_i - goal_i) // 2 + abs(curr_u - goal_u)
    return max(1, cost)


def astarsearch(goal_string: str, start_string: str = "MI", limit: int = 20000):
    # Agenda stores: [state, g_cost, f_cost]
    agenda = [[start_string, 0, estimate_steps(start_string, goal_string)]]
    parents = {start_string: None}
    visited = set()  # Visited is tracked on expansion
    
    expand_count = 0
    agenda_max_len = 1
    
    while agenda:
        agenda_max_len = max(agenda_max_len, len(agenda))
        
        # Pick state with lowest f_cost (tie-breaker: lowest index / first encountered)
        best_idx = 0
        min_f = agenda[0][2]
        for i in range(1, len(agenda)):
            if agenda[i][2] < min_f:
                min_f = agenda[i][2]
                best_idx = i
                
        current_state, current_g, current_f = agenda.pop(best_idx)
        
        if current_state in visited:
            continue
        visited.add(current_state)
        
        if current_state == goal_string:
            path = []
            curr = goal_string
            while curr is not None:
                path.append(curr)
                curr = parents[curr]
            path.reverse()
            
            print(f"Number of Expansions: {expand_count}")
            print(f"Max Agenda: {agenda_max_len}")
            print(f"Solution Length: {len(path)}")
            print(f"Solution: {path}")
            return path, expand_count, agenda_max_len
        
        if expand_count >= limit:
            break
            
        expand_count += 1
        children = extend_rules(current_state)
        
        for child in children:
            if child not in visited:
                parents[child] = current_state
                g_cost = current_g + 1
                h_cost = estimate_steps(child, goal_string)
                f_cost = g_cost + h_cost
                agenda.append([child, g_cost, f_cost])
                
        agenda_max_len = max(agenda_max_len, len(agenda))
        
    return None, expand_count, agenda_max_len
