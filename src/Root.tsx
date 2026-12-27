import React from 'react';
import {Composition} from 'remotion';
import {HideVid} from './hide/Full';
export const Root: React.FC = () => <Composition id="HideVid" component={HideVid} width={1080} height={1920} fps={30} durationInFrames={456} />;
