import React from 'react';
import {Composition} from 'remotion';
import {StCambu} from './st-cambu/Full';
export const Root: React.FC = () => <Composition id="StCambu" component={StCambu} width={1080} height={1920} fps={30} durationInFrames={1152} />;
