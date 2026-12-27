import React from 'react';
import {Composition} from 'remotion';
import {ExWindow} from './ex-window/Full';
export const Root: React.FC = () => <Composition id="ExWindow" component={ExWindow} width={1080} height={1920} fps={30} durationInFrames={1083} />;
