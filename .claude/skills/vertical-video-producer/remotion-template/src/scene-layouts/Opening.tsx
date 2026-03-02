// Opening 布局 - 粒子爆炸 + Logo 光晕 + 网格背景（百分比时间轴 + 视觉增强版）
import React from "react";
import {
  AbsoluteFill,
  useCurrentFrame,
  useVideoConfig,
  staticFile,
} from "remotion";
import { Audio } from "@remotion/media";
import { noise2D } from "@remotion/noise";
import { useProgress, atProgress, ANIMATION_TIMING } from "../utils/animation";

interface OpeningProps {
  audioFile: string;
  narration: string;
  title: string;
  subtitle?: string;
  brand: {
    primary: string;
    primaryDim: string;
    secondary: string;
    gradientStart: string;
    gradientEnd: string;
  };
}

// 爆炸粒子组件
const ExplosionParticle: React.FC<{
  index: number;
  progress: number;
  color: string;
  centerX: number;
  centerY: number;
}> = ({ index, progress, color, centerX, centerY }) => {
  const frame = useCurrentFrame();
  const angle = (index / 20) * Math.PI * 2 + Math.sin(index) * 0.5;
  const speed = 80 + (index % 5) * 30;
  const size = 4 + (index % 3) * 3;

  const distance = progress * speed;
  const x = Math.cos(angle) * distance;
  const y = Math.sin(angle) * distance;
  const opacity = progress < 0.3 ? progress / 0.3 : 1 - (progress - 0.3) / 0.7;
  const scale = 1 - progress * 0.5;

  return (
    <div
      style={{
        position: "absolute",
        left: centerX,
        top: centerY,
        width: size,
        height: size,
        borderRadius: "50%",
        background: color,
        boxShadow: `0 0 ${size * 2}px ${color}`,
        transform: `translate(${x}px, ${y}px) scale(${scale})`,
        opacity: opacity * 0.8,
      }}
    />
  );
};

// 光晕脉冲组件
const GlowPulse: React.FC<{
  progress: number;
  color: string;
  size: number;
}> = ({ progress, color, size }) => {
  const frame = useCurrentFrame();
  const pulseScale = 1 + Math.sin(frame * 0.1) * 0.15;
  const opacity = 0.3 + Math.sin(frame * 0.08) * 0.15;

  return (
    <div
      style={{
        position: "absolute",
        left: "50%",
        top: "35%",
        transform: `translate(-50%, -50%) scale(${pulseScale * progress})`,
        width: size,
        height: size,
        borderRadius: "50%",
        background: `radial-gradient(circle, ${color}60 0%, transparent 70%)`,
        opacity: opacity * progress,
        filter: "blur(20px)",
      }}
    />
  );
};

// Logo 组装碎片
const LogoFragment: React.FC<{
  index: number;
  progress: number;
  isCenter: boolean;
  color: string;
  glowColor: string;
}> = ({ index, progress, isCenter, color, glowColor }) => {
  const positions = [
    { x: -180, y: -120 },
    { x: 180, y: -120 },
    { x: -180, y: 120 },
    { x: 180, y: 120 },
    { x: 0, y: 0 },
  ];

  const pos = positions[index];
  const x = pos.x * (1 - progress);
  const y = pos.y * (1 - progress);
  const scale = 0.5 + progress * 0.5;
  const rotate = (1 - progress) * (index * 45 - 90);
  const opacity = progress;

  return (
    <div
      style={{
        position: "absolute",
        left: "50%",
        top: "50%",
        width: isCenter ? 110 : 70,
        height: isCenter ? 110 : 70,
        background: color,
        borderRadius: isCenter ? 18 : 10,
        transform: `translate(-50%, -50%) translate(${x}px, ${y}px) scale(${scale}) rotate(${rotate}deg)`,
        opacity,
        boxShadow: `0 0 ${30 * progress}px ${glowColor}`,
      }}
    />
  );
};

export const Opening: React.FC<OpeningProps> = ({
  audioFile,
  narration,
  title,
  subtitle,
  brand,
}) => {
  const frame = useCurrentFrame();
  const progress = useProgress();
  const { width, height } = useVideoConfig();

  // 爆炸粒子（0-25%）
  const explosionProgress = atProgress(progress, 0, 0.25);
  const particles = React.useMemo(() =>
    Array.from({ length: 20 }, (_, i) => ({ id: i }))
  , []);

  // Logo 组装（10%-40%）
  const logoProgress = atProgress(progress, 0.1, 0.4);

  // 光晕脉冲（持续）
  const glowProgress = atProgress(progress, 0.15, 0.35);

  // 标题（35%-50%）
  const titleOpacity = atProgress(progress, 0.35, 0.48);
  const titleY = atProgress(progress, 0.35, 0.48, 30, 0);

  // 副标题（42%-55%）
  const subtitleOpacity = subtitle ? atProgress(progress, 0.42, 0.55) : 0;

  // 装饰线（50%-65%）
  const lineWidth = atProgress(progress, 0.5, 0.65, 0, 350);

  // 网格背景脉冲
  const gridOpacity = 0.3 + Math.sin(frame * 0.05) * 0.1;

  // 噪声背景
  const noiseOpacity = noise2D(frame * 0.01, 0) * 0.08 + 0.04;

  // 字幕
  const captionOpacity = atProgress(progress, ANIMATION_TIMING.caption.start, ANIMATION_TIMING.caption.end);

  // 中心坐标
  const centerX = width / 2;
  const centerY = height * 0.35;

  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(135deg, ${brand.gradientStart} 0%, ${brand.gradientEnd} 100%)`,
        fontFamily: "'Noto Sans SC', sans-serif",
        overflow: "hidden",
      }}
    >
      {/* 网格背景 */}
      <div
        style={{
          position: "absolute",
          top: 0,
          left: 0,
          right: 0,
          bottom: 0,
          background: `
            linear-gradient(${brand.primary}15 1px, transparent 1px),
            linear-gradient(90deg, ${brand.primary}15 1px, transparent 1px)
          `,
          backgroundSize: "50px 50px",
          opacity: gridOpacity,
        }}
      />

      {/* 噪声背景层 */}
      <AbsoluteFill
        style={{
          opacity: noiseOpacity,
          background: `radial-gradient(circle at 50% 50%, ${brand.primary} 0%, transparent 50%)`,
        }}
      />

      {/* 爆炸粒子 */}
      {particles.map((p) => (
        <ExplosionParticle
          key={p.id}
          index={p.id}
          progress={explosionProgress}
          color={brand.primary}
          centerX={centerX}
          centerY={centerY}
        />
      ))}

      {/* 光晕脉冲 - 多层 */}
      <GlowPulse progress={glowProgress} color={brand.primary} size={400} />
      <GlowPulse progress={glowProgress * 0.7} color={brand.secondary} size={300} />

      {/* Logo 碎片组装 */}
      <div
        style={{
          position: "absolute",
          left: "50%",
          top: "35%",
          transform: "translate(-50%, -50%)",
          width: 300,
          height: 300,
        }}
      >
        {[0, 1, 2, 3, 4].map((i) => (
          <LogoFragment
            key={i}
            index={i}
            progress={logoProgress}
            isCenter={i === 4}
            color={i === 4 ? brand.primary : brand.primaryDim}
            glowColor={brand.primary}
          />
        ))}
      </div>

      {/* 主标题 */}
      <div
        style={{
          position: "absolute",
          top: "55%",
          left: "50%",
          transform: `translateX(-50%) translateY(${titleY}px)`,
          textAlign: "center",
          opacity: titleOpacity,
        }}
      >
        <div
          style={{
            fontSize: 68,
            fontWeight: 900,
            background: `linear-gradient(135deg, ${brand.primary} 0%, ${brand.secondary} 100%)`,
            WebkitBackgroundClip: "text",
            WebkitTextFillColor: "transparent",
            letterSpacing: 2,
            textShadow: `0 0 40px ${brand.primary}40`,
          }}
        >
          {title}
        </div>
        {subtitle && (
          <div
            style={{
              fontSize: 28,
              color: "rgba(255,255,255,0.7)",
              marginTop: 16,
              opacity: subtitleOpacity,
              letterSpacing: 1,
            }}
          >
            {subtitle}
          </div>
        )}
      </div>

      {/* 装饰线 */}
      <div
        style={{
          position: "absolute",
          bottom: 200,
          left: "50%",
          transform: "translateX(-50%)",
          width: lineWidth,
          height: 3,
          background: `linear-gradient(90deg, transparent, ${brand.primary}, ${brand.secondary}, ${brand.primary}, transparent)`,
          boxShadow: `0 0 15px ${brand.primary}`,
        }}
      />

      {/* 角落装饰 */}
      <div
        style={{
          position: "absolute",
          top: 30,
          left: 30,
          width: 60,
          height: 60,
          borderTop: `2px solid ${brand.primary}40`,
          borderLeft: `2px solid ${brand.primary}40`,
          opacity: atProgress(progress, 0.6, 0.75),
        }}
      />
      <div
        style={{
          position: "absolute",
          bottom: 30,
          right: 30,
          width: 60,
          height: 60,
          borderBottom: `2px solid ${brand.primary}40`,
          borderRight: `2px solid ${brand.primary}40`,
          opacity: atProgress(progress, 0.6, 0.75),
        }}
      />

      {/* 字幕 */}
      <div
        style={{
          position: "absolute",
          bottom: 60,
          left: "50%",
          transform: "translateX(-50%)",
          background: "#FFD700",
          color: "#000",
          padding: "14px 28px",
          borderRadius: 10,
          fontSize: 26,
          fontWeight: 600,
          textAlign: "center",
          opacity: captionOpacity,
          maxWidth: "85%",
          lineHeight: 1.4,
        }}
      >
        {narration}
      </div>

      <Audio src={staticFile(`audio/${audioFile}`)} />
    </AbsoluteFill>
  );
};
