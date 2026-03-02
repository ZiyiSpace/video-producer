import {Composition} from 'remotion';
import {CANVAS_SIZE} from './design';

// 导入场景组件（AI 将生成这些文件）
// import {Scene001} from './scenes/Scene001';
// import {Scene002} from './scenes/Scene002';
// ... 根据版本导入对应场景

// 导入完整视频组合
// import {SkillNameFull} from './SkillNameFull';

export const RemotionRoot: React.FC = () => {
  return (
    <>
      {/* 单个场景预览（调试用） */}
      {/* <Composition
        id="Scene001"
        component={Scene001}
        durationInFrames={180}
        fps={CANVAS_SIZE.fps}
        width={CANVAS_SIZE.width}
        height={CANVAS_SIZE.height}
      /> */}

      {/* 完整视频组合 */}
      {/* <Composition
        id="SkillNameFull"
        component={SkillNameFull}
        durationInFrames={TOTAL_FRAMES}
        fps={CANVAS_SIZE.fps}
        width={CANVAS_SIZE.width}
        height={CANVAS_SIZE.height}
      /> */}
    </>
  );
};
