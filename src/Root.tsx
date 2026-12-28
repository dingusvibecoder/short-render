import React from 'react';
import {Composition} from 'remotion';
import {ExDepth} from './ex-depth/Full';
export const Root: React.FC = () => <Composition id="ExDepth" component={ExDepth} width={1080} height={1920} fps={30} durationInFrames={989} />;
