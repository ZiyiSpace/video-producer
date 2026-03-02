// PainPoint 布局 - 虚警效果 + 裂痕 + 抖动（百分比时间轴 + 视觉增强版）
import React from "react";
import {
  AbsoluteFill,
  useCurrentFrame,
  staticFile,
} from "remotion";
import { Audio } from "@remotion/media";
import { useProgress, atProgress, staggerIn, ANIMATION_TIMING } from "../utils/animation";

interface PainPointProps {
  audioFile: string;
  narration: string;
  title: string;
  points: string[];
  brand: {
    primary: string;
    primaryDim: string;
    secondary: string;
    gradientStart: string;
    gradientEnd: string;
  };
}

// 裂痕 SVG 组件
const CrackOverlay: React.FC<{ opacity: number }> = ({ opacity }) => (
  <svg
    width="100%"
    height="100%"
    style={{
      position: "absolute",
      top: 0,
      left: 0,
      pointerEvents: "none",
      opacity,
    }}
  >
    {/* 主裂痕 */}
    <path
      d="M0,400 L200,300 L350,350 L500,280 L700,380"
      fill="none"
      stroke="#ff4757"
      strokeWidth="3"
      opacity="0.4"
    />
    <path
      d="M1080,200 L900,350 L750,300 L600,400 L400,350 L200,450 L0,500"
      fill="none"
      stroke="#ff4757"
      strokeWidth="2"
      opacity="0.3"
    />
    {/* 分支裂痕 */}
    <path
      d="M200,300 L180,350 L220,380"
      fill="none"
      stroke="#ff4757"
      strokeWidth="2"
      opacity="0.5"
    />
    <path
      d="M600,400 L580,450 L620,480 L660,450"
      fill="none"
      stroke="#ff4757"
      strokeWidth="2"
      opacity="0.4"
    />
  </svg>
);

// 警告条组件
const WarningBar: React.FC<{ opacity: number; flash: boolean }> = ({ opacity, flash }) => (
  <div
    style={{
      position: "absolute",
    top: 0,
    left: 0,
    right: 0,
    height: 50,
    background: flash ? "#ff4757" : "#cc3333",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    gap: 15,
    opacity,
    transition: "background 0.1s",
  }}
  >
    <span style={{ fontSize: 20 }}>⚠️</span>
    <span style={{ fontSize: 18, fontWeight: 700, color: "#fff" }}>
      警告：以下问题可能导致效率下降
    </span>
    <span style={{ fontSize: 20 }}>⚠️</span>
  </div>
);

export const PainPoint: React.FC<PainPointProps> = ({
  audioFile,
  narration,
  title,
  points,
  brand,
}) => {
  const frame = useCurrentFrame();
  const progress = useProgress();

  // 警告条闪烁（周期 0.5 秒 = 15 帧）
  const warningFlash = Math.floor(frame / 15) % 2 === 0;
  const warningOpacity = atProgress(progress, 0.02, 0.08);

  // 震动效果（前 20%）
  const shakeProgress = atProgress(progress, 0, 0.2, 1, 0);
  const shake = Math.sin(frame * 0.8) * shakeProgress * 8;

  // 裂痕效果
  const crackOpacity = atProgress(progress, 0.1, 0.25) * 0.6;

  // 左侧滑入
  const leftSlide = atProgress(progress, 0.08, 0.25);
  // 右侧滑入
  const rightSlide = atProgress(progress, 0.18, 0.35);

  // 列表项依次入场 + 抖动
  const listAnimations = points.map((_, i) => {
    const anim = staggerIn(progress, i, points.length, 0.28, 0.75, 0.08);
    // 添加抖动效果
    const jitterX = Math.sin(frame * 0.3 + i * 2) * 2 * anim.opacity;
    const jitterY = Math.cos(frame * 0.4 + i * 3) * 1.5 * anim.opacity;
    return {
      ...anim,
      jitterX,
      jitterY,
    };
  });

  // 脉冲分隔线
  const pulseLineOpacity = 0 + Math.sin(frame * 0.15) * 0.5;

  // 字幕
  const captionOpacity = atProgress(progress, ANIMATION_TIMING.caption.start, ANIMATION_TIMING.caption.end);

  // 图标映射
  const icons = ["❌", "⚠️", "🚫", "💢", "⚡", "🔥"];

  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(180deg, #1a0a2e 0%, #0f0f1a 50%, #1a1a2e 100%)`,
        fontFamily: "'Noto Sans SC', sans-serif",
        transform: `translateX(${shake}px)`,
      }}
    >
      {/* 警告条 */}
      <WarningBar opacity={warningOpacity} flash={warningFlash} />

      {/* 裂痕叠加层 */}
      <CrackOverlay opacity={crackOpacity} />

      {/* 左侧：标题区 */}
      <div
        style={{
          position: "absolute",
          left: 0,
          top: 60,
          width: "45%",
          height: "calc(100% - 120px)",
          padding: 40,
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          transform: `translateX(${atProgress(leftSlide, 0, 1, -200, 0)}px)`,
          opacity: leftSlide,
        }}
      >
        <div
          style={{
            fontSize: 56,
            fontWeight: 900,
            color: "#ff4757",
            marginBottom: 20,
            textShadow: "0 0 20px rgba(255,71,87,0.5)",
          }}
        >
          {title}
        </div>
        <div
          style={{
            fontSize: 24,
            color: "rgba(255,255,255,0.6)",
            lineHeight: 1.6,
          }}
        >
          传统方案的困境
        </div>

        {/* 大警告图标 */}
        <div
          style={{
            marginTop: 30,
            fontSize: 100,
            opacity: atProgress(progress, 0.25, 0.35),
            filter: "drop-shadow(0 0 30px rgba(255,71,87,0.8))",
            animation: warningFlash ? "pulse 0.3s ease-in-out infinite" : "none",
          }}
        >
          ⚠️
        </div>
      </div>

      {/* 脉冲分隔线 */}
      <div
        style={{
          position: "absolute",
          left: "45%",
          top: 80,
          width: 4,
          height: "calc(100% - 140px)",
          background: `linear-gradient(180deg, transparent, #ff4757, #ff4757, transparent)`,
          opacity: pulseLineOpacity * atProgress(progress, 0.12, 0.22),
          boxShadow: "0 0 20px rgba(255,71,87,0.8)",
        }}
      />

      {/* 右侧：痛点列表 */}
      <div
        style={{
          position: "absolute",
          right: 0,
          top: 60,
          width: "50%",
          height: "calc(100% - 120px)",
          padding: 40,
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          transform: `translateX(${atProgress(rightSlide, 0, 1, 200, 0)}px)`,
          opacity: rightSlide,
        }}
      >
        {points.map((point, i) => (
          <div
            key={i}
            style={{
              display: "flex",
              alignItems: "center",
              gap: 16,
              marginBottom: 24,
              opacity: listAnimations[i].opacity,
              transform: `translateX(${listAnimations[i].jitterX + listAnimations[i].y}px) translateY(${listAnimations[i].y}px) scale(${listAnimations[i].scale})`,
              padding: "12px 16px",
              background: "rgba(255,71,87,0.1)",
              borderRadius: 12,
              border: "1px solid rgba(255,71,87,0.3)",
            }}
          >
            <span style={{ fontSize: 36 }}>{icons[i % icons.length]}</span>
            <span
              style={{
                fontSize: 26,
                color: "rgba(255,255,255,0.95)",
                fontWeight: 500,
              }}
            >
              {point}
            </span>
          </div>
        ))}
      </div>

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
