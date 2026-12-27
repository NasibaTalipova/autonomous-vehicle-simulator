"""Grid-based planning and safety-state simulation; no real vehicle control."""
import argparse, heapq, json
def astar(grid,start,goal):
    if not grid or not grid[0] or any(len(r)!=len(grid[0]) for r in grid): raise ValueError("rectangular grid required")
    def valid(p): return 0<=p[0]<len(grid) and 0<=p[1]<len(grid[0]) and grid[p[0]][p[1]]==0
    if not valid(start) or not valid(goal): return None
    def h(p): return abs(p[0]-goal[0])+abs(p[1]-goal[1])
    q=[(h(start),0,start)]; cost={start:0}; prev={}
    while q:
        _,g,p=heapq.heappop(q)
        if g!=cost[p]: continue
        if p==goal:
            path=[p]
            while p in prev: p=prev[p]; path.append(p)
            return path[::-1]
        for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            n=(p[0]+dr,p[1]+dc)
            if valid(n) and g+1<cost.get(n,float("inf")):
                cost[n]=g+1; prev[n]=p; heapq.heappush(q,(g+1+h(n),g+1,n))
    return None
def safety_state(distance_cm,age_s):
    if distance_cm is None or age_s is None or age_s<0 or age_s>1 or distance_cm<0: return "STOP"
    if distance_cm<=65: return "STOP"
    if distance_cm<=150: return "SLOW"
    return "NORMAL"
def main():
    demo=[[0,0,1,0],[0,0,1,0],[1,0,0,0],[0,0,0,0]]
    path=astar(demo,(0,0),(3,3))
    print(json.dumps({"grid":demo,"path":path,"safety_examples":[safety_state(d,0.2) for d in (55,100,200)]},indent=2))
if __name__=="__main__": main()
