// CTA 布局 - 光芒效果 + 粒子环绕 + 按钮脉冲（百分比时间轴 + 视觉增强版）
import React from "react";
import {
  AbsoluteFill,
  useCurrentFrame,
  staticFile,
} from "remotion";
import { Audio } from "@remotion/media";
import { useProgress, atProgress, staggerIn, ANIMATION_TIMING } from "../utils/animation";

interface CTAProps {
  audioFile: string;
  narration: string;
  mainText: string;
  subText?: string;
  icons?: string[];
  brand: {
    primary: string;
    primaryDim: string;
    secondary: string;
    gradientStart: string;
    gradientEnd: string;
  };
}

// 光芒射线组件
const LightRay: React.FC<{
  angle: number;
  length: number;
  opacity: number;
  color: string;
  centerX: number;
  centerY: number;
}> = ({ angle, length, opacity, color, centerX, centerY }) => {
  const endX = centerX + Math.cos(angle) * length;
  const endY = centerY + Math.sin(angle) * length;

  return (
    <div
      style={{
        position: "absolute",
        left: centerX,
        top: centerY,
        width: length,
        height: 2,
        background: `linear-gradient(90deg, ${color}80, transparent)`,
        transform: `rotate(${angle}rad)`,
        transformOrigin: "left center",
        opacity,
        filter: "blur(1px)",
      }}
    />
  );
};

// 环绕粒子组件
const OrbitParticle: React.FC<{
  index: number;
  total: number;
  progress: number;
  frame: number;
  color: string;
  centerX: number;
  centerY: number;
}> = ({ index, total, progress, frame, color, centerX, centerY }) => {
  const baseAngle = (index / total) * Math.PI * 2;
  const orbitSpeed = 0.015 + (index % 3) * 0.005;
  const angle = baseAngle + frame * orbitSpeed;
  const radius = 140 + (index % 4) * 20;
  const size = 3 + (index % 3) * 2;

  const x = Math.cos(angle) * radius;
  const y = Math.sin(angle) * radius * 0.6; // 椭圆轨道
  const twinkle = 0.5 + Math.sin(frame * 0.1 + index) * 0.5;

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
        boxShadow: `0 0 ${size * 3}px ${color}`,
        transform: `translate(${x}px, ${y}px)`,
        opacity: progress * twinkle,
      }}
    />
  );
};

// 脉冲按钮组件
const PulseButton: React.FC<{
  icon: string;
  label: string;
  scale: number;
  opacity: number;
  pulsePhase: number;
  color: string;
}> = ({ icon, label, scale, opacity, pulsePhase, color }) => {
  const frame = useCurrentFrame();
  const pulse = Math.sin(frame * 0.15 + pulsePhase) * 0.1 + 1;
  const glow = Math.sin(frame * 0.1 + pulsePhase) * 0.5 + 0.5;

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        alignItems: "center",
        gap: 12,
        transform: `scale(${scale * pulse})`,
        opacity,
      }}
    >
      {/* 按钮背景 */}
      <div
        style={{
          width: 100,
          height: 100,
          borderRadius: 28,
          background: `linear-gradient(135deg, ${color}30, ${color}10)`,
          border: `2px solid ${color}60`,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          boxShadow: `
            0 0 ${30 * glow}px ${color}50,
            inset 0 0 20px ${color}20
          `,
          position: "relative",
        }}
      >
        <span style={{ fontSize: 50 }}>{icon}</span>

        {/* 脉冲环 */}
        <div
          style={{
            position: "absolute",
            width: "100%",
            height: "100%",
            borderRadius: 28,
            border: `2px solid ${color}`,
            opacity: glow * 0.5,
            animation: "pulse 1.5s ease-out infinite",
          }}
        />
      </div>

      {/* 标签 */}
      <span
        style={{
          fontSize: 18,
          fontWeight: 600,
          color: "#fff",
          textShadow: `0 0 10px ${color}`,
        }}
      >
        {label}
      </span>
    </div>
  );
};

export const CTA: React.FC<CTAProps> = ({
  audioFile,
  narration,
  mainText,
  subText,
  icons = ["👍", "⭐", "➕"],
  brand,
}) => {
  const frame = useCurrentFrame();
  const progress = useProgress();

  // 中心坐标
  const centerX = 540; // 1080 / 2
  const centerY = 640; // 1920 * 0.35

  // 光芒射线（8-25%）
  const raysOpacity = atProgress(progress, 0.08, 0.25) * 0.6;
  const rays = React.useMemo(() =>
    Array.from({ length: 16 }, (_, i) => ({
      angle: (i / 16) * Math.PI * 2,
      length: 200 + (i % 4) * 50,
    }))
  , []);

  // 环绕粒子（持续）
  const orbitParticles = React.useMemo(() =>
    Array.from({ length: 30 }, (_, i) => ({ id: i }))
  , []);
  const orbitProgress = atProgress(progress, 0.1, 0.35);

  // 按钮脉冲入场（15-45%）
  const buttonAnimations = icons.map((_, i) =>
    staggerIn(progress, i, icons.length, 0.15, 0.45, 0.1)
  );

  // 文字淡入（40-55%）
  const textOpacity = atProgress(progress, 0.4, 0.55);
  const textY = atProgress(progress, 0.4, 0.55, 20, 0);

  // 中心光晕（持续）
  const glowPulse = 0.4 + Math.sin(frame * 0.08) * 0.2;
  const glowScale = 1 + Math.sin(frame * 0.1) * 0.1;

  // 背景渐变动画
  const bgShift = Math.sin(frame * 0.02) * 0.1;

  // 字幕
  const captionOpacity = atProgress(progress, ANIMATION_TIMING.caption.start, ANIMATION_TIMING.caption.end);

  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(
          180deg,
          ${brand.gradientStart} 0%,
          ${brand.gradientEnd} ${50 + bgShift * 10}%,
          ${brand.gradientStart} 100%
        )`,
        fontFamily: "'Noto Sans SC', sans-serif",
        overflow: "hidden",
      }}
    >
      {/* 背景光晕 */}
      <div
        style={{
          position: "absolute",
          left: "50%",
          top: "35%",
          transform: `translate(-50%, -50%) scale(${glowScale})`,
          width: 500,
          height: 500,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${brand.primary}30 0%, transparent 60%)`,
          opacity: glowPulse,
          filter: "blur(60px)",
        }}
      />

      {/* 光芒射线 */}
      {rays.map((ray, i) => (
        <LightRay
          key={i}
          angle={ray.angle}
          length={ray.length}
          opacity={raysOpacity}
          color={brand.primary}
          centerX={centerX}
          centerY={centerY}
        />
      ))}

      {/* 环绕粒子 */}
      {orbitParticles.map((p) => (
        <OrbitParticle
          key={p.id}
          index={p.id}
          total={30}
          progress={orbitProgress}
          frame={frame}
          color={brand.primary}
          centerX={centerX}
          centerY={centerY}
        />
      ))}

      {/* 内容容器 */}
      <div
        style={{
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          alignItems: "center",
          height: "100%",
          gap: 50,
        }}
      >
        {/* 按钮组 */}
        <div
          style={{
            display: "flex",
            gap: 50,
            alignItems: "center",
          }}
        >
          {icons.map((icon, i) => (
            <PulseButton
              key={i}
              icon={icon}
              label={i === 0 ? "点赞" : i === 1 ? "收藏" : "关注"}
              scale={buttonAnimations[i].scale}
              opacity={buttonAnimations[i].opacity}
              pulsePhase={i * 0.5}
              color={brand.primary}
            />
          ))}
        </div>

        {/* 文字 */}
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            gap: 16,
            opacity: textOpacity,
            transform: `translateY(${textY}px)`,
          }}
        >
          <p
            style={{
              fontSize: 42,
              fontWeight: 900,
              margin: 0,
              background: `linear-gradient(135deg, ${brand.primary} 0%, ${brand.secondary} 100%)`,
              WebkitBackgroundClip: "text",
              WebkitTextFillColor: "transparent",
              textShadow: `0 0 30px ${brand.primary}40`,
              letterSpacing: 1,
            }}
          >
            {mainText}
          </p>
          {subText && (
            <p
              style={{
                fontSize: 28,
                margin: 0,
                color: "rgba(255,255,255,0.85)",
                fontWeight: 500,
              }}
            >
              {subText}
            </p>
          )}
        </div>
      </div>

      {/* 底部装饰渐变 */}
      <div
        style={{
          position: "absolute",
          bottom: 0,
          left: 0,
          right: 0,
          height: 200,
          background: `linear-gradient(0deg, ${brand.gradientStart}40, transparent)`,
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
          fontSize: 28,
          fontWeight: 600,
          textAlign: "center",
          opacity: captionOpacity,
          maxWidth: "90%",
          lineHeight: 1.4,
          boxShadow: "0 4px 20px rgba(255,215,0,0.3)",
        }}
      >
        {narration}
      </div>

      <Audio src={staticFile(`audio/${audioFile}`)} />
    </AbsoluteFill>
  );
};
