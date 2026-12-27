import React from 'react';
import {Composition} from 'remotion';
import {AngleVid} from './angle/Full';
export const Root: React.FC = () => <Composition id="AngleVid" component={AngleVid} width={1080} height={1920} fps={30} durationInFrames={432} />;
