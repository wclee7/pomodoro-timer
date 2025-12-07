import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// Vite 설정 파일
export default defineConfig({
  plugins: [react()],                // React 플러그인 사용
  base: '/pomodoro-timer/',         // GitHub Pages 배포를 위한 기본 경로 설정
  resolve: {
    extensions: ['.js', '.jsx']      // 자동으로 처리할 파일 확장자
  },
  esbuild: {
    loader: "jsx",                   // JSX 파일 처리를 위한 로더 설정
    include: /src\/.*\.jsx?$/,       // JSX 처리할 파일 패턴
    exclude: []                      // 제외할 파일 패턴
  },
  optimizeDeps: {
    esbuildOptions: {
      loader: {
        '.js': 'jsx'                 // .js 파일도 JSX로 처리
      }
    }
  }
}) 