import React from 'react';
import {Composition} from 'remotion';
import {StCcat} from './st-ccat/Full';
export const Root: React.FC = () => <Composition id="StCcat" component={StCcat} width={1080} height={1920} fps={30} durationInFrames={684} />;
