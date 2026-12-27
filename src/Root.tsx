import React from 'react';
import {Composition} from 'remotion';
import {SliceVid} from './slice/Full';
export const Root: React.FC = () => <Composition id="SliceVid" component={SliceVid} width={1080} height={1920} fps={30} durationInFrames={456} />;
