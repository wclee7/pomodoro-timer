import React, { useState, useEffect } from 'react';
import styled from 'styled-components';

// 타이머 전체를 감싸는 컨테이너 스타일링
const TimerContainer = styled.div`
  text-align: center;
  padding: 2.5rem;
  // 반투명한 다크 모드 배경과 블러 효과
  background: rgba(30, 41, 59, 0.7);
  backdrop-filter: blur(20px);
  border-radius: 24px;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
  width: 90%;
  max-width: 400px;
  border: 1px solid rgba(255, 255, 255, 0.1);  // 미세한 테두리 효과
`;

// 시간을 표시하는 큰 숫자 디스플레이
const TimeDisplay = styled.div`
  font-size: 7rem;                 // 큰 글자 크기
  font-weight: 700;
  color: #E2E8F0;
  margin: 2rem 0;
  font-family: 'Inter', sans-serif;
  text-shadow: 0 0 20px rgba(148, 163, 184, 0.2);
  letter-spacing: -2px;            // 숫자 간격 조정
`;

// 버튼을 감싸는 컨테이너
const ButtonContainer = styled.div`
  display: flex;
  gap: 1.2rem;                     // 버튼 사이 간격
  justify-content: center;
  margin-top: 2.5rem;
`;

// 버튼 스타일링
const Button = styled.button`
  padding: 1rem 2.2rem;
  font-size: 1.1rem;
  font-weight: 600;
  border: none;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s ease;       // 부드러운 호버 효과
  // props.primary 여부에 따라 다른 스타일 적용
  background: ${props => props.primary ? '#3B82F6' : 'rgba(51, 65, 85, 0.9)'};
  color: ${props => props.primary ? '#ffffff' : '#94A3B8'};
  border: 1px solid ${props => props.primary ? '#60A5FA' : 'rgba(148, 163, 184, 0.2)'};

  // 호버 효과
  &:hover {
    transform: translateY(-2px);    // 살짝 위로 떠오르는 효과
    box-shadow: 0 8px 20px rgba(59, 130, 246, 0.3);
    background: ${props => props.primary ? '#2563EB' : 'rgba(71, 85, 105, 0.9)'};
  }

  // 클릭 효과
  &:active {
    transform: translateY(0);
  }
`;

// 진행 상태바 컨테이너
const ProgressBar = styled.div`
  width: 100%;
  height: 8px;
  background: rgba(51, 65, 85, 0.6);
  border-radius: 4px;
  margin: 2rem 0;
  overflow: hidden;
  box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.2);
`;

// 진행 상태를 나타내는 바
const Progress = styled.div`
  width: ${props => props.progress}%;  // 진행률에 따라 너비 조정
  height: 100%;
  background: linear-gradient(90deg, #3B82F6 0%, #60A5FA 100%);
  transition: width 1s linear;
  box-shadow: 0 0 10px rgba(59, 130, 246, 0.5);
`;

// 상태 메시지 스타일링
const StatusText = styled.div`
  color: #94A3B8;
  font-size: 1.1rem;
  margin-top: 1rem;
  font-weight: 500;
`;

// Timer 컴포넌트
const Timer = () => {
  // 상태 관리를 위한 useState 훅
  const [minutes, setMinutes] = useState(25);           // 분 상태
  const [seconds, setSeconds] = useState(0);            // 초 상태
  const [isRunning, setIsRunning] = useState(false);    // 타이머 실행 상태
  const [progress, setProgress] = useState(100);        // 진행률 상태

  // 전체 시간 계산 (25분을 초로 변환)
  const totalSeconds = 25 * 60;
  const currentSeconds = minutes * 60 + seconds;

  // 타이머 로직을 처리하는 useEffect 훅
  useEffect(() => {
    let interval;
    
    if (isRunning) {
      interval = setInterval(() => {
        if (seconds > 0) {
          setSeconds(seconds - 1);
        } else if (minutes > 0) {
          setMinutes(minutes - 1);
          setSeconds(59);
        } else {
          clearInterval(interval);
          setIsRunning(false);
        }
        
        // 진행률 계산 및 업데이트
        const newProgress = ((minutes * 60 + seconds) / totalSeconds) * 100;
        setProgress(newProgress);
      }, 1000);  // 1초마다 실행
    }

    // 컴포넌트 언마운트 시 인터벌 정리
    return () => clearInterval(interval);
  }, [isRunning, minutes, seconds]);

  // 타이머 시작 함수
  const startTimer = () => {
    setIsRunning(true);
  };

  // 타이머 일시정지 함수
  const pauseTimer = () => {
    setIsRunning(false);
  };

  // 타이머 리셋 함수
  const resetTimer = () => {
    setIsRunning(false);
    setMinutes(25);
    setSeconds(0);
    setProgress(100);
  };

  return (
    <TimerContainer>
      <ProgressBar>
        <Progress progress={progress} />
      </ProgressBar>
      <TimeDisplay>
        {String(minutes).padStart(2, '0')}:{String(seconds).padStart(2, '0')}
      </TimeDisplay>
      <StatusText>
        {isRunning ? '집중하세요!' : '시작할 준비가 되셨나요?'}
      </StatusText>
      <ButtonContainer>
        <Button primary onClick={isRunning ? pauseTimer : startTimer}>
          {isRunning ? '일시정지' : '시작'}
        </Button>
        <Button onClick={resetTimer}>리셋</Button>
      </ButtonContainer>
    </TimerContainer>
  );
};

export default Timer; 