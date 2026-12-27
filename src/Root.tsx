import React from 'react';
import {Composition} from 'remotion';
import {BeepVid} from './beep/Full';
export const Root: React.FC = () => <Composition id="BeepVid" component={BeepVid} width={1080} height={1920} fps={30} durationInFrames={468} />;
