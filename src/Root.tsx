import React from 'react';
import {Composition} from 'remotion';
import {CtrlVid} from './ctrl/Full';
export const Root: React.FC = () => <Composition id="CtrlVid" component={CtrlVid} width={1080} height={1920} fps={30} durationInFrames={420} />;
