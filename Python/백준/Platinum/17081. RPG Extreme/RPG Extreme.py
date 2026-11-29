import sys
import random, math
input = sys.stdin.readline

class User:
    def __init__(self, start: tuple, arr: list, MOB_INFO: dict, BOX_INFO: dict):
        # 주인공 정보
        self.CUR_HP : int = 20  # 최대 체력
        self.REM_HP  : int = 20 # 현재 체력
        self.ATT: int = 2       # 현재 공격력
        self.DEF: int = 2       # 현재 방어력

        self.LV      : int = 1  # 현재 레벨
        self.CUR_EXP : int = 0  # 현재 경험치

        self.W       : int = 0  # 현재 무기
        self.A       : int = 0  # 현재 방어구
        self.O       : set = set()      # 현재 장신구들

        self.START   : tuple = start    # 시작 위치
        self.x, self.y       = start    # 현재 위치

        self.MAP     : list = arr       # 현재 맵 정보
        self.MOB_INFO: dict = MOB_INFO  # 몬스터 정보
        self.BOX_INFO: dict = BOX_INFO  # 상자 정보

        self.KILLER  : str  = ''        # 주인공을 죽인 대상

    @property # 레벨에 따라 자동 계산하게
    def MAX_EXP(self):
        return self.LV * 5

    def move(self, dx: int, dy: int, N: int, M: int): # 이동 함수
        nx, ny = self.x + dx, self.y + dy

        # 이동 가능한 경우만 위치를 바꿈
        if 0 <= nx < N and 0 <= ny < M and self.MAP[nx][ny] != '#':
            self.x, self.y = nx, ny

    def play_turn(self): # 생존, 죽음, 승리 중 하나 반환
        x, y = self.x, self.y   # 현재 위치
        cell = self.MAP[x][y]   # 현재 칸의 정보

        if cell == '^':     # 가시 함정
            self.REM_HP -= 1 if 'DX' in self.O else 5       # 장신구 착용시 데미지 1
            if self.REM_HP <= 0 and self.die('SPIKE TRAP'): # 가시 밟아서 죽은 경우
                return 'DEAD'

        elif cell == 'B':   # 상자
            self.get_items(self.BOX_INFO[(x, y)])   # 아이템 획득
            self.MAP[x][y] = '.'                    # 상자 위치를 '.'으로 표시

        elif cell in '&M':  # 몬스터
            is_boss = (cell == 'M') # 보스인지 확인

            # 전투 결과
            win, name, exp = self.fight_mob(self.MOB_INFO[(x, y)], is_boss)

            if win: # 승리시
                self.win_fight(exp)     # 경험치에 따른 정보 업데이트
                self.MAP[x][y] = '.'    # 몬스터 위치 '.'으로 표시
                if is_boss:             # 보스인 경우 게임 끝
                    return 'WIN'

            elif self.die(name):        # 죽은 경우 게임 끝
                return 'DEAD'

        return 'ALIVE'

    def die(self, killer: str): # 주인공이 죽었을때
        if 'RE' in self.O:              # 부활 장신구 확인
            self.O.remove('RE')         # 사용 후 소멸
            self.REM_HP = self.CUR_HP   # 체력 초기화
            self.x, self.y = self.START # 위치 초기화
            return False

        self.REM_HP = 0
        self.KILLER = killer
        return True

    def win_fight(self, exp: int): # 전투 승리시
        if 'HR' in self.O:  # 장신구 보유시 피 회복
            self.REM_HP = min(self.CUR_HP, self.REM_HP + 3)

        if 'EX' in self.O:  # 장신구 보유시 경험치 1.2배
            exp = exp * 12 // 10

        self.CUR_EXP += exp
        if self.CUR_EXP >= self.MAX_EXP:    # 레벨업
            self.LV     += 1
            self.CUR_HP += 5
            self.ATT    += 2
            self.DEF    += 2
            self.REM_HP  = self.CUR_HP
            self.CUR_EXP = 0

    def get_items(self, ITEM: tuple): # 상자를 만남
        # ITEM = (아이템 타입, 정보)
        match ITEM[0]:
            case 'W':   # 무기
                self.W = ITEM[1]

            case 'A':   # 갑옷
                self.A = ITEM[1]

            case 'O':
                if len(self.O) < 4: # 4개 미만인 경우
                    self.O.add(ITEM[1])

    def fight_mob(self, MOB: tuple, is_boss: bool): # 몬스터와 전투
        # MOB = (이름, 공격력, 방어력, 최대 체력, 경험치)

        # 장신구 확인
        CO = 'CO' in self.O
        DX = 'DX' in self.O
        HU = 'HU' in self.O and is_boss

        rem_mob_hp = MOB[3] # 현재 몬스터 체력

        user_att = self.ATT + self.W    # 전체 공격력
        user_def = self.DEF + self.A    # 전체 방어력

        if HU:  # 장신구 보유 & 보스 시 체력 회복
            self.REM_HP = self.CUR_HP

        first_user_hit = True   # 유저의 첫 공격
        first_boss_hit = HU     # 보스의 첫 공격

        while True:
            # 주인공이 공격
            dmg = user_att
            if first_user_hit:
                if CO:
                    dmg *= 3 if DX else 2   # 장신구 보유시 3배 나머지 2배

                first_user_hit = False

            rem_mob_hp -= max(1, dmg - MOB[2])

            if rem_mob_hp <= 0:
                return True, MOB[0], MOB[4]

            # 몬스터가 공격
            if first_boss_hit:  # 조건 만족시 1회 회피
                first_boss_hit = False
            else:
                self.REM_HP -= max(1, MOB[1] - user_def)

            if self.REM_HP <= 0:
                return False, MOB[0], 0

    
def main():
    # 1 <= N, M <= 100, 2 <= N x M
    N, M = map(int, input().strip().split()) # 맵 크기

    K = 0          # 몬스터 수
    L = 0          # 상자 수
    arr = []       # 맵 정보

    for i in range(N):
        row = list(input().strip())
        arr.append(row)

        # 몬스터 개수
        K += (row.count('&') + row.count('M'))

        # 상자 개수
        L += row.count('B')

        if '@' in row: # 주인공 위치 확인
            j = row.index('@')
            start = (i, j)
            row[j] = '.' # 시작 위치 빈칸으로 수정

    D = {'L': (0, -1), 'R': (0, 1), 'U': (-1, 0), 'D': (1, 0)} # 방향 정보
    S = list(input().strip()) # 이동 정보

    MOB_INFO = {} # 몬스터 정보: key = 좌표, val = 내용
    for _ in range(K):
        row = list(input().strip().split())
        R, C = map(lambda x: int(x)-1, row[:2]) # 자동으로 -1씩

        MOB_INFO[(R, C)] =  (row[2], *map(int, row[3:]))

    BOX_INFO = {} # 상자 정보: key = 좌표, val = 내용
    for _ in range(L):
        row = list(input().strip().split())
        R, C = map(lambda x: int(x)-1, row[:2])
        val = int(row[3]) if row[2] != 'O' else row[3] # 장신구인 경우만 문자형태

        BOX_INFO[(R, C)] = (row[2], val)

    user = User(start, arr, MOB_INFO, BOX_INFO) # 객체 생성

    turn = 0        # 턴 정보
    result = 'ALIVE'# 주인공 정보

    for d in S:
        turn += 1
        user.move(*D[d], N, M)
        result = user.play_turn()
        if result != 'ALIVE':   # 죽은 경우 종료
            break

    if result != 'DEAD':    # 안죽은 경우
        arr[user.x][user.y] = '@'   # 맵에 주인공 위치 표시

    out = [''.join(row) for row in user.MAP]            # 맵
    out.append(f'Passed Turns : {turn}')                # 턴 횟수
    out.append(f'LV : {user.LV}')                       # 레벨
    out.append(f'HP : {user.REM_HP}/{user.CUR_HP}')     # 피 
    out.append(f'ATT : {user.ATT}+{user.W}')            # 공격력
    out.append(f'DEF : {user.DEF}+{user.A}')            # 방어력
    out.append(f'EXP : {user.CUR_EXP}/{user.MAX_EXP}')  # 경험치

    # 최종 결과
    if result == 'WIN':
        out.append('YOU WIN!')
    elif result == 'DEAD':
        out.append(f'YOU HAVE BEEN KILLED BY {user.KILLER}..')
    else:
        out.append('Press any key to continue.')

    print('\n'.join(out))

    
if __name__ == '__main__':
    main()  

"""
"""