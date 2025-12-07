import React from 'react';
import styled from 'styled-components';
import Timer from './components/Timer';

// styled-components를 사용한 메인 컨테이너 스타일링
// flex를 사용하여 세로 중앙 정렬, 전체 높이 설정
const AppContainer = styled.div`
  display: flex;
  flex-direction: column;          // 세로 방향으로 요소 배치
  align-items: center;             // 가로축 중앙 정렬
  min-height: 100vh;               // 최소 높이를 뷰포트 높이로 설정
  background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);  // 어두운 그라데이션 배경
  padding: 2rem;                   // 전체 여백 설정
`;

// 타이틀 스타일링
const Title = styled.h1`
  color: #E2E8F0;                  // 밝은 회색 계열 텍스트 색상
  margin-bottom: 3rem;             // 하단 여백
  font-size: 2.5rem;               // 글자 크기
  font-weight: 700;                // 글자 두께 (볼드)
  text-shadow: 0 2px 10px rgba(0, 0, 0, 0.5);  // 텍스트에 그림자 효과
  letter-spacing: -1px;            // 글자 간격을 좁게 설정
`;

// 메인 App 컴포넌트
function App() {
  return (
    <AppContainer>
      <Title>뽀모도로 타이머</Title>
      <Timer />                    {/* Timer 컴포넌트 렌더링 */}
    </AppContainer>
  );
}

export default App; 