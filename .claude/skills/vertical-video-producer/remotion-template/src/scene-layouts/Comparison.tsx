// Comparison 布局 - 对比卡片 + 数字滚动 + 环形进度图（百分比时间轴 + 视觉增强版）
import React from "react";
import {
  AbsoluteFill,
  useCurrentFrame,
  staticFile,
} from "remotion";
import { Audio } from "@remotion/media";
import { useProgress, atProgress, staggerIn, ANIMATION_TIMING } from "../utils/animation";

interface ComparisonProps {
  audioFile: string;
  narration: string;
  title: string;
  beforeValue: string;
  afterValue: string;
  beforeLabel: string;
  afterLabel: string;
  boostValue?: string;
  extraStats?: { label: string; value: string }[];
  brand: {
    primary: string;
    primaryDim: string;
    secondary: string;
    gradientStart: string;
    gradientEnd: string;
  };
}

// 环形进度组件
const ProgressRing: React.FC<{
  progress: number;
  color: string;
  size?: number;
  label?: string;
}> = ({ progress, color, size = 100, label }) => {
  const frame = useCurrentFrame();
  const radius = (size / 2) - 8;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference - (progress / 100) * circumference;

  return (
    <svg width={size} height={size} style={{ transform: `rotate(-90deg)` }}>
      {/* 背景圆环 */}
      <circle
        cx={size / 2}
        cy={size / 2}
        r={radius}
        fill="none"
        stroke={color}
        strokeWidth={6}
        opacity={0.3}
      />
      {/* 进度圆环 */}
      <circle
        cx={size / 2}
        cy={size / 2}
        r={radius}
        fill="none"
        stroke={color}
        strokeWidth={6}
        strokeDasharray={`${strokeDashoffset} ${circumference - strokeDashoffset}`}
        strokeLinecap="round"
        style={{
            filter: `drop-shadow(0 0 10px ${color})`,
          }}
        transform={`rotate(-${progress * 3.6}deg)`}
      />
      {/* 中心文字 */}
      {label && (
        <text
          x={size / 2}
          y={size / 2}
          textAnchor="middle"
          dominantBaseline="middle"
          fill={color}
          fontSize={18}
          fontWeight={700}
        >
          {Math.round(progress)}%
        </text>
      )}
    </svg>
  );
};

// 数字滚动动画
const useRollingNumber = (target: number, progress: number, duration: number = 0.2) => {
  const start = duration * 0.6;
  const end = start + 0.15;

  if (progress < start) return 0;
  if (progress > end) return target;

  const t = (progress - start) / (end - start);
  return Math.floor(t * target);
};

export const Comparison: React.FC<ComparisonProps> = ({
  audioFile,
  narration,
  title,
  beforeValue,
  afterValue,
  beforeLabel,
  afterLabel,
  boostValue,
  extraStats,
  brand,
}) => {
  const frame = useCurrentFrame();
  const progress = useProgress();

  // 标题
  const titleScale = atProgress(progress, 0.05, 0.18, 0.9, 1);
  const titleOpacity = atProgress(progress, 0.05, 0.15);

  // 卡片入场
  const leftCardX = atProgress(progress, 0.15, 0.3, -100, 0);
  const leftCardOpacity = atProgress(progress, 0.15, 0.28);
  const rightCardX = atProgress(progress, 0.25, 0.4, 100, 0);
  const rightCardOpacity = atProgress(progress, 0.25, 0.38);

  // 环形进度动画
  const ringProgress = atProgress(progress, 0.35, 0.55);
  const beforeRingValue = useRollingNumber(30, ringProgress);
  const afterRingValue = useRollingNumber(95, ringProgress);

  // 效率数字滚动
  const boostNumberProgress = atProgress(progress, 0.5, 0.7);
  const boostNumber = useRollingNumber(
    parseInt(boostValue?.replace(/[^0-9]/g, "") || 0),
    boostNumberProgress
  );

  // 进度条
  const barProgress = atProgress(progress, 0.55, 0.75);

  // 额外数据
  const extraAnimations = (extraStats || []).map((_, i) =>
    staggerIn(progress, i, extraStats?.length || 1, 0.65, 0.85, 0.05)
  );

  // 字幕
  const captionOpacity = atProgress(progress, ANIMATION_TIMING.caption.start, ANIMATION_TIMING.caption.end);

  return (
    <AbsoluteFill
      style={{
        background: `linear-gradient(180deg, ${brand.gradientStart} 0%, ${brand.gradientEnd} 100%)`,
        fontFamily: "'Noto Sans SC', sans-serif",
      }}
    >
      {/* 标题 */}
      <div
        style={{
          position: "absolute",
          top: "8%",
          left: "50%",
          transform: `translateX(-50%) scale(${titleScale})`,
          textAlign: "center",
          opacity: titleOpacity,
        }}
      >
        <div
          style={{
            fontSize: 48,
            fontWeight: 900,
            color: "#fff",
          }}
        >
          {title}
        </div>
      </div>

      {/* 环形进度对比区 */}
      <div
        style={{
          position: "absolute",
          top: "25%",
          left: "50%",
          transform: "translateX(-50%)",
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          gap: 60,
          opacity: atProgress(progress, 0.3, 0.5),
        }}
      >
        {/* 左侧环形（传统） */}
        <div style={{ textAlign: "center" }}>
          <ProgressRing
            progress={beforeRingValue}
            color="#ff6b6b"
            size={120}
            label={beforeLabel}
          />
          <div style={{ color: "#ff6b6b", fontSize: 18, marginTop: 10, fontWeight: 600 }}>
            {beforeLabel}
          </div>
        </div>

        {/* 箭头 */}
        <div
          style={{
            fontSize: 48,
            color: brand.primary,
            opacity: atProgress(progress, 0.38, 0.45),
          }}
        >
          →
        </div>

        {/* 右侧环形（AI） */}
        <div style={{ textAlign: "center" }}>
          <ProgressRing
            progress={afterRingValue}
            color="#4ade80"
            size={120}
            label={afterLabel}
          />
          <div style={{ color: "#4ade80", fontSize: 18, marginTop: 10, fontWeight: 600 }}>
            {afterLabel}
          </div>
        </div>
      </div>

      {/* 效率提升大数字 */}
      {boostValue && (
        <div
          style={{
            position: "absolute",
            top: "55%",
            left: "50%",
            transform: "translateX(-50%)",
            textAlign: "center",
          }}
        >
          <div
            style={{
            fontSize: 80,
            fontWeight: 900,
            background: `linear-gradient(135deg, ${brand.primary}, ${brand.secondary})`,
            WebkitBackgroundClip: "text",
            WebkitTextFillColor: "transparent",
            textShadow: `0 0 30px ${brand.primary}`,
          }}
        >
            {boostNumber}x
          </div>
          <div style={{ fontSize: 28, color: "rgba(255,255,255,0.8)", marginTop: 8 }}>
            效率提升
          </div>
        </div>
      )}

      {/* 对比进度条 */}
      <div
        style={{
          position: "absolute",
          bottom: "28%",
          left: "50%",
          transform: "translateX(-50%)",
          width: "70%",
          maxWidth: 400,
        }}
      >
        <div
          style={{
            height: 8,
            background: "rgba(255,255,255,0.1)",
            borderRadius: 4,
            position: "relative",
          }}
        >
          <div
            style={{
            position: "absolute",
            left: 0,
            top: 0,
            height: "100%",
            width: `${barProgress}%`,
            background: `linear-gradient(90deg, #ff6b6b, #4ade80)`,
            borderRadius: 4,
          }}
          />
          <div
            style={{
            position: "absolute",
            left: 0,
            top: "50%",
            transform: "translateY(-50%)",
            display: "flex",
            justifyContent: "space-between",
            width: "100%",
            padding: "0 10px",
          }}
          >
            <span style={{ color: "#ff6b6b", fontSize: 14, fontWeight: 600 }}>
              {beforeValue}
            </span>
            <span style={{ color: "#4ade80", fontSize: 14, fontWeight: 600 }}>
              {afterValue}
            </span>
          </div>
        </div>
      </div>

      {/* 额外数据 */}
      {extraStats && extraStats.length > 0 && (
        <div
          style={{
            position: "absolute",
            bottom: "18%",
            left: "50%",
            transform: "translateX(-50%)",
            display: "flex",
            gap: 40,
          }}
        >
          {extraStats.map((stat, i) => (
            <div
              key={i}
              style={{
                textAlign: "center",
                opacity: extraAnimations[i].opacity,
              }}
            >
              <div style={{ fontSize: 28, fontWeight: 700, color: brand.primary }}>
                {stat.value}
              </div>
              <div style={{ fontSize: 14, color: "rgba(255,255,255,0.6)", marginTop: 4 }}>
                {stat.label}
              </div>
            </div>
          ))}
        </div>
      )}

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
