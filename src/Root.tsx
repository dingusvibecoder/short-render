import React from 'react';
import {Composition} from 'remotion';
import {Episode} from './Episode';
import {Episode2} from './Episode2';
import tl from '../timeline.json';
import tl2 from '../timeline2.json';
// One composition per episode. Later episodes add their own timeline here.
export const Root: React.FC = () => (
  <>
    <Composition id="PelagiaEp1" component={Episode} width={1080} height={1920} fps={tl.fps} durationInFrames={tl.total} />
    <Composition id="PelagiaEp2" component={Episode2} width={1080} height={1920} fps={tl2.fps} durationInFrames={tl2.total} />
  </>
);
