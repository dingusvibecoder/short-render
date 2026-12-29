import React from 'react';
import {Composition} from 'remotion';
import {StCwifi} from './st-cwifi/Full';
export const Root: React.FC = () => <Composition id="StCwifi" component={StCwifi} width={1080} height={1920} fps={30} durationInFrames={921} />;
