import React from 'react';
import {Composition} from 'remotion';
import {ChatVid} from './chat/Full';
export const Root: React.FC = () => <Composition id="ChatVid" component={ChatVid} width={1080} height={1920} fps={30} durationInFrames={420} />;
