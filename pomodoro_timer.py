import tkinter as tk        # GUI 생성을 위한 기본 라이브러리
from tkinter import ttk     # tkinter의 개선된 위젯을 위한 모듈
import time                 # 시간 관련 기능을 위한 모듈
from math import floor      # 소수점 버림을 위한 함수

class PomodoroTimer:
    def __init__(self):
        """
        클래스 초기화 메서드
        앱의 기본 설정과 색상 테마를 정의합니다.
        """
        # 색상 테마 정의 - 파스텔톤의 부드러운 색상들
        self.colors = {
            'bg_gradient': ['#FFE2EC', '#FFF4D9', '#E2F6FF'],  # 배경 그라데이션용 3단계 색상
            'card_bg': '#FFFFFF',                              # 메인 카드 배경색 (흰색)
            'primary': '#FF8FB1',                             # 주요 버튼 색상 (파스텔 핑크)
            'secondary': '#E9ECEF',                           # 보조 버튼 색상 (연한 회색)
            'text': '#4A4E69',                                # 주요 텍스트 색상 (진한 퍼플그레이)
            'text_light': '#9A8C98',                          # 보조 텍스트 색상 (연한 퍼플그레이)
            'progress': '#FFB3C6',                            # 프로그레스 바 색상 (연한 핑크)
            'shadow': '#00000010'                             # 그림자 색상 (투명도 10%의 검정)
        }

        # 메인 윈도우(창) 설정
        self.root = tk.Tk()                                   # 메인 윈도우 생성
        self.root.title("✨ 뽀모도로 타이머")                  # 창 제목 설정
        self.root.geometry("500x700")                         # 창 크기 설정 (너비x높이)
        self.root.configure(bg=self.colors['bg_gradient'][0]) # 기본 배경색 설정
        
        # 타이머 관련 변수들 초기화
        self.minutes = 25           # 기본 25분 설정
        self.seconds = 0           # 초 초기화
        self.is_running = False    # 타이머 실행 상태
        self.progress = 100        # 진행률 (100%)
        self.total_seconds = 25 * 60  # 전체 시간(초)
        
        # UI 구성 메서드 호출
        self.setup_ui()
        
    def setup_ui(self):
        """
        사용자 인터페이스를 구성하는 메서드
        모든 시각적 요소들을 생성하고 배치합니다.
        """
        # 1. 배경 그라데이션 생성
        self.bg_canvas = tk.Canvas(
            self.root,
            width=500,
            height=700,
            highlightthickness=0    # 캔버스 테두리 제거
        )
        self.bg_canvas.place(x=0, y=0)  # 캔버스를 창의 좌상단에 배치
        
        # 그라데이션 효과 생성 (픽셀 단위로 색상 변화)
        for i in range(700):  # 세로 700픽셀에 대해 반복
            # 색상 계산 로직
            if i < 233:  # 상단 1/3 영역
                # 첫 번째 색상에서 두 번째 색상으로의 그라데이션
                r1, g1, b1 = int(self.colors['bg_gradient'][0][1:3], 16), int(self.colors['bg_gradient'][0][3:5], 16), int(self.colors['bg_gradient'][0][5:7], 16)
                r2, g2, b2 = int(self.colors['bg_gradient'][1][1:3], 16), int(self.colors['bg_gradient'][1][3:5], 16), int(self.colors['bg_gradient'][1][5:7], 16)
            else:  # 하단 2/3 영역
                # 두 번째 색상에서 세 번째 색상으로의 그라데이션
                r1, g1, b1 = int(self.colors['bg_gradient'][1][1:3], 16), int(self.colors['bg_gradient'][1][3:5], 16), int(self.colors['bg_gradient'][1][5:7], 16)
                r2, g2, b2 = int(self.colors['bg_gradient'][2][1:3], 16), int(self.colors['bg_gradient'][2][3:5], 16), int(self.colors['bg_gradient'][2][5:7], 16)
            
            # 현재 위치의 비율에 따른 색상 계산
            ratio = (i % 233) / 233
            r = int(r1 * (1 - ratio) + r2 * ratio)  # 빨강 성분 계산
            g = int(g1 * (1 - ratio) + g2 * ratio)  # 초록 성분 계산
            b = int(b1 * (1 - ratio) + b2 * ratio)  # 파랑 성분 계산
            
            # RGB 색상을 16진수 문자열로 변환
            color = f'#{r:02x}{g:02x}{b:02x}'
            # 가로선 그리기 (그라데이션 효과)
            self.bg_canvas.create_line(0, i, 500, i, fill=color)
        
        # 2. 배경 장식용 원형 요소 추가
        for i in range(5):
            x = 50 + i * 100        # x 좌표 계산 (100픽셀 간격)
            y = 100 + (i % 2) * 50  # y 좌표 계산 (50픽셀 간격으로 지그재그)
            radius = 20 + (i % 3) * 10  # 원의 크기 변화
            # 반투명한 원 그리기
            self.bg_canvas.create_oval(
                x-radius, y-radius, x+radius, y+radius,
                fill=self.colors['bg_gradient'][i % 3],
                outline=self.colors['bg_gradient'][i % 3],
                stipple='gray50'  # 50% 투명도 효과
            )

        # 3. 메인 카드 프레임 생성
        self.main_frame = tk.Frame(
            self.root,
            bg=self.colors['card_bg'],
            padx=40,  # 좌우 패딩
            pady=40   # 상하 패딩
        )
        # 프레임을 화면 중앙에 배치
        self.main_frame.place(relx=0.5, rely=0.5, anchor='center')
        
        # 그림자 효과를 위한 캔버스
        canvas = tk.Canvas(
            self.main_frame,
            width=400,
            height=500,
            bg=self.colors['card_bg'],
            highlightthickness=0
        )
        canvas.place(x=0, y=0)
        
        # 타이틀
        title_label = tk.Label(
            self.main_frame,
            text="뽀모도로 타이머",
            font=('Pretendard', 24, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['card_bg']
        )
        title_label.pack(pady=(0, 30))
        
        # 프로그레스 바 커스텀
        style = ttk.Style()
        style.configure(
            "Custom.Horizontal.TProgressbar",
            troughcolor=self.colors['secondary'],
            background=self.colors['progress'],
            thickness=10
        )
        
        # 프로그레스 바
        self.progress_bar = ttk.Progressbar(
            self.main_frame,
            style="Custom.Horizontal.TProgressbar",
            length=300,
            mode='determinate',
            value=100
        )
        self.progress_bar.pack(pady=20)
        
        # 타이머 표시
        self.time_display = tk.Label(
            self.main_frame,
            font=('Pretendard', 72, 'bold'),
            fg=self.colors['text'],
            bg=self.colors['card_bg']
        )
        self.time_display.pack(pady=20)
        
        # 상태 메시지
        self.status_label = tk.Label(
            self.main_frame,
            text="✨ 시작할 준비가 되셨나요?",
            font=('Pretendard', 14),
            fg=self.colors['text_light'],
            bg=self.colors['card_bg']
        )
        self.status_label.pack(pady=10)
        
        # 버튼 프레임
        button_frame = tk.Frame(self.main_frame, bg=self.colors['card_bg'])
        button_frame.pack(pady=30)
        
        # 버튼 스타일 함수
        def create_button(parent, text, command, is_primary=True):
            btn = tk.Button(
                parent,
                text=text,
                command=command,
                font=('Pretendard', 12, 'bold'),
                width=12,
                height=2,
                relief='flat',
                cursor='hand2',
                bg=self.colors['primary'] if is_primary else self.colors['secondary'],
                fg='white' if is_primary else self.colors['text'],
                activebackground=self.colors['progress'] if is_primary else self.colors['secondary']
            )
            btn.bind('<Enter>', lambda e: btn.config(
                bg=self.colors['progress'] if is_primary else self.colors['secondary']
            ))
            btn.bind('<Leave>', lambda e: btn.config(
                bg=self.colors['primary'] if is_primary else self.colors['secondary']
            ))
            return btn
        
        # 시작/일시정지 버튼
        self.start_button = create_button(button_frame, "시작", self.toggle_timer)
        self.start_button.pack(side='left', padx=5)
        
        # 리셋 버튼
        self.reset_button = create_button(button_frame, "리셋", self.reset_timer, False)
        self.reset_button.pack(side='left', padx=5)
        
        self.update_display()
        
    def toggle_timer(self):
        """타이머 시작/정지 토글"""
        self.is_running = not self.is_running
        self.start_button.config(text="일시정지" if self.is_running else "시작")
        self.status_label.config(
            text="🎯 집중하세요!" if self.is_running else "✨ 시작할 준비가 되셨나요?"
        )
        
        if self.is_running:
            self.run_timer()
            
    def run_timer(self):
        """타이머 실행 로직"""
        if not self.is_running:
            return
            
        if self.seconds > 0:
            self.seconds -= 1
        elif self.minutes > 0:
            self.minutes -= 1
            self.seconds = 59
        else:
            self.is_running = False
            self.start_button.config(text="시작")
            self.status_label.config(text="🎉 타이머가 완료되었습니다!")
            return
            
        current_seconds = self.minutes * 60 + self.seconds
        self.progress = (current_seconds / self.total_seconds) * 100
        self.progress_bar['value'] = self.progress
        
        self.update_display()
        self.root.after(1000, self.run_timer)
        
    def reset_timer(self):
        """타이머 리셋"""
        self.is_running = False
        self.minutes = 25
        self.seconds = 0
        self.progress = 100
        self.progress_bar['value'] = 100
        self.start_button.config(text="시작")
        self.status_label.config(text="✨ 시작할 준비가 되셨나요?")
        self.update_display()
        
    def update_display(self):
        """타이머 디스플레이 업데이트"""
        self.time_display.config(
            text=f"{str(self.minutes).zfill(2)}:{str(self.seconds).zfill(2)}"
        )
        
    def run(self):
        """앱 실행"""
        self.root.mainloop()

if __name__ == "__main__":
    app = PomodoroTimer()
    app.run() 