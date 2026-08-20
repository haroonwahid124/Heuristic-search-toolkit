import single_agent_gui as gui
import pygame
import sys
import heapq

class Utilities:
    # Easy
    rowIn = 5
    colIn = 5
    obstaclesIn = {(1, 0), (1, 2)}
    exitIn = (0, 3)
    escaperIn = (4, 0)
    lecturerIn = [(3, 4)]

    # Hard
    # rowIn = 10
    # colIn = 16
    # obstaclesIn = {
    #     (1, 1), (1, 2), (3, 4), (4, 1), (0, 5), (0, 4),
    #     (5, 3), (5, 4), (5, 5), (5, 6), (2, 3), (1, 3),
    #     (2, 6), (2, 7), (2, 8), (1, 8), (6, 7), (6, 8),
    #     (6, 10), (6, 11), (2, 5), (1, 11), (1, 12), (1, 13),
    #     (1, 14), (4, 11), (4, 12), (4, 13), (4, 14), (3, 13),
    #     (3, 12), (7, 0), (7, 1), (7, 2)
    # }
    # exitIn = (0, 6)
    # escaperIn = (9, 0)
    # lecturerIn = [(0, 0), (7, 12), (2, 9)]

    # Open Road
    # rowIn = 10
    # colIn = 16
    # obstaclesIn = set()
    # exitIn = (0, 3)
    # escaperIn = (9, 0)
    # lecturerIn = [(0, 0), (7, 12), (2, 9)]

    # Helper to check if a tile is within 1 square of any lecturer
    def near_lecturer(self, r, c):
        for lr, lc in self.lecturerIn:
            if abs(lr - r) <= 1 and abs(lc - c) <= 1:
                return True
        return False

    # Check bounds, obstacles, and lecturer zones
    def is_valid(self, r, c):
        if r < 0 or r >= self.rowIn or c < 0 or c >= self.colIn:
            return False
        if (r, c) in self.obstaclesIn:
            return False
        if self.near_lecturer(r, c):
            return False
        return True

    # Manhattan distance heuristic
    def get_heuristic(self, pos, goal):
        return abs(pos[0] - goal[0]) + abs(pos[1] - goal[1])

    # A* search to find shortest path to the exit
    def get_route(self, escaper_row, escaper_col):
        start = (escaper_row, escaper_col)
        goal = self.exitIn

        # Priority queue stores: (f_score, tie_breaker_id, current_node, g_score)
        agenda = []
        count = 0
        h_start = self.get_heuristic(start, goal)
        heapq.heappush(agenda, (h_start, count, start, 0))

        parents = {start: None}
        g_scores = {start: 0}
        visited = set()
        expansions = 0

        # up, down, left, right
        moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while agenda:
            _, _, curr, g = heapq.heappop(agenda)

            if curr in visited:
                continue
            visited.add(curr)

            # Reached exit
            if curr == goal:
                path = []
                temp = curr
                while temp is not None:
                    path.append(temp)
                    temp = parents[temp]
                path.reverse()

                print(f"Expansions: {expansions}, Route length: {len(path) - 1}")
                return path[1:]

            expansions += 1

            for dr, dc in moves:
                nr, nc = curr[0] + dr, curr[1] + dc
                nxt = (nr, nc)

                if self.is_valid(nr, nc):
                    new_g = g + 1
                    if nxt not in g_scores or new_g < g_scores[nxt]:
                        g_scores[nxt] = new_g
                        parents[nxt] = curr
                        count += 1
                        f = new_g + self.get_heuristic(nxt, goal)
                        heapq.heappush(agenda, (f, count, nxt, new_g))

        print("No path found.")
        return []


def main():
    utils = Utilities()
    game = gui.GridGame(utils)

    while game.running:
        game.update_mouse()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game.running = False
            game.handle_keys(event)
            game.handle_buttons(event)

        game.draw()
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
