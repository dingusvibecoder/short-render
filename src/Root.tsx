import React from 'react';
import {Composition} from 'remotion';
import {ExCable} from './ex-cable/Full';
export const Root: React.FC = () => <Composition id="ExCable" component={ExCable} width={1080} height={1920} fps={30} durationInFrames={1023} />;
