// 动画工具函数 - 百分比时间轴
import { useCurrentFrame, useVideoConfig, interpolate } from "remotion";

/**
 * 获取当前播放进度 (0~1)
 * 根据场景总时长自动计算
 */
export function useProgress(): number {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return frame / Math.max(durationInFrames, 1);
}

/**
 * 根据进度插值
 * @param progress 当前进度 0~1
 * @param start 开始百分比 (如 0.1 表示 10%)
 * @param end 结束百分比 (如 0.25 表示 25%)
 * @param from 起始值
 * @param to 目标值
 */
export function atProgress(
  progress: number,
  start: number,
  end: number,
  from: number = 0,
  to: number = 1
): number {
  return interpolate(progress, [start, end], [from, to], {
    extrapolateRight: "clamp",
    extrapolateLeft: "clamp",
  });
}

/**
 * 根据进度淡入
 */
export function fadeIn(progress: number, start: number, end: number): number {
  return atProgress(progress, start, end, 0, 1);
}

/**
 * 根据进度淡出
 */
export function fadeOut(progress: number, start: number, end: number): number {
  return atProgress(progress, start, end, 1, 0);
}

/**
 * 根据进度滑入 (X轴)
 */
export function slideInX(
  progress: number,
  start: number,
  end: number,
  distance: number
): number {
  return atProgress(progress, start, end, distance, 0);
}

/**
 * 根据进度滑入 (Y轴)
 */
export function slideInY(
  progress: number,
  start: number,
  end: number,
  distance: number
): number {
  return atProgress(progress, start, end, distance, 0);
}

/**
 * 根据进度缩放
 */
export function scaleIn(
  progress: number,
  start: number,
  end: number,
  from: number = 0.5
): number {
  return atProgress(progress, start, end, from, 1);
}

/**
 * 依次入场动画（用于列表项）
 * @param progress 当前进度
 * @param index 列表项索引
 * @param total 总数量
 * @param start 整体开始百分比
 * @param end 整体结束百分比
 * @param stagger 每项间隔百分比
 */
export function staggerIn(
  progress: number,
  index: number,
  total: number,
  start: number = 0.2,
  end: number = 0.6,
  stagger: number = 0.05
): { opacity: number; y: number; scale: number } {
  const itemStart = start + index * stagger;
  const itemEnd = itemStart + (end - start) / total;

  return {
    opacity: fadeIn(progress, itemStart, itemEnd),
    y: slideInY(progress, itemStart, itemEnd, 30),
    scale: scaleIn(progress, itemStart, itemEnd, 0.9),
  };
}

/**
 * 标准动画时机配置
 */
export const ANIMATION_TIMING = {
  // 字幕
  caption: { start: 0.05, end: 0.12 },

  // 标题区
  title: { start: 0.1, end: 0.22 },
  subtitle: { start: 0.2, end: 0.32 },

  // 内容区
  contentStart: 0.25,
  contentEnd: 0.75,
  contentStagger: 0.06,  // 每项间隔

  // 装饰/收尾
  decoration: { start: 0.8, end: 0.95 },
} as const;
