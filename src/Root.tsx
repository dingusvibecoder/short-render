import React from 'react';
import {Composition} from 'remotion';
import {SockVid} from './sock/Full';
export const Root: React.FC = () => <Composition id="SockVid" component={SockVid} width={1080} height={1920} fps={30} durationInFrames={462} />;
