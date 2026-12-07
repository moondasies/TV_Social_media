import {Composition} from 'remotion';
import {ChartReaction, defaultProps, ReelProps} from './ChartReaction';

export const Root: React.FC = () => (
  <Composition
    id="ChartReaction"
    component={ChartReaction}
    width={1080}
    height={1920}
    fps={30}
    durationInFrames={240}
    defaultProps={defaultProps}
    calculateMetadata={({props}) => ({durationInFrames: Math.round((props as ReelProps).duration * 30)})}
  />
);
