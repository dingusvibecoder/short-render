import React from 'react';
import {Composition} from 'remotion';
import {StCgym} from './st-cgym/Full';
export const Root: React.FC = () => <Composition id="StCgym" component={StCgym} width={1080} height={1920} fps={30} durationInFrames={920} />;
