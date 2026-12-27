import React from 'react';
import {Composition} from 'remotion';
import {ToastVid} from './toast/Full';
export const Root: React.FC = () => <Composition id="ToastVid" component={ToastVid} width={1080} height={1920} fps={30} durationInFrames={444} />;
