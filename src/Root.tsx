import React from 'react';
import {Composition} from 'remotion';
import {Episode} from './Episode';
import tl from '../timeline.json';
// One composition per episode. Later episodes add their own timeline here.
export const Root: React.FC = () => (
  <Composition id="PelagiaEp1" component={Episode} width={1080} height={1920} fps={tl.fps} durationInFrames={tl.total} />
);
