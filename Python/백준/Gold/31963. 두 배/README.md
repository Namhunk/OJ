# [Gold III] 두 배 - 31963 

[문제 링크](https://acmicpc.net/problem/31963) 

### 성능 요약

메모리: 39696 KB, 시간: 111 ms, 언어: Python 3, 점수: 100점

### 분류

그리디, 수학

### 제출 일자

2026년 12월 14일 13:54:02

### 문제 설명

<p>길이 $N$인 양의 정수열 $A_1, \dots , A_N$이 주어진다. 이 수열을 오름차순으로 만들려 한다. 수열 $A_1, \dots , A_N$이 오름차순이라는 것은, 각 $i$ ($1 ≤ i ≤ N - 1$)에 대해 $A_i ≤ A_{i+1}$이라는 것이다.</p>

<p>수열 $A$를 오름차순으로 만들기 위해, 수열 $A$에 다음 연산을 몇 번이든 반복해서 적용할 수 있다.</p>

<ul>
<li>어떤 $i$ ($1 ≤ i ≤ N$)에 대해 $A_i$에 $2$를 곱한다.</li>
</ul>

<p>연산을 최소 횟수로 적용해서 $A$를 오름차순으로 만들고 싶다. 이때, 최소 횟수를 구하라.</p>

### 입력 

 <p>첫 번째 줄에 $N$이 주어진다.</p>

<p>두 번째 줄에 $A_1, \dots , A_N$이 주어진다.</p>

### 출력 

 <p>첫 번째 줄에 답을 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>12</td><td class="subtask-body"><p>각 $i$ ($1 ≤ i ≤ N$)에 대해, $A_i = 1$ 또는 $A_i = 2$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>10</td><td class="subtask-body"><p>각 $i$ ($1 ≤ i ≤ N$)에 대해, $A_i = 2^{k_i}$를 만족하는 $0$ 이상의 정수 $k_i$가 존재</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>11</td><td class="subtask-body"><p>$N ≤ 10$</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>19</td><td class="subtask-body"><p>각 $i$ ($1 ≤ i ≤ N$)에 대해, $A_i = 2$ 또는 $A_i = 3$</p>
</td></tr><tr data-subtask-id="5"><td>5</td><td>20</td><td class="subtask-body"><p>각 $i$ ($1 ≤ i ≤ N - 1$)에 대해, $A_i ≥ A_{i+1}$</p>
</td></tr><tr data-subtask-id="6"><td>6</td><td>28</td><td class="subtask-body"><p>추가 제약 조건 없음</p>
</td></tr></tbody></table></div>

