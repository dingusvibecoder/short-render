import React from 'react';
import {Composition} from 'remotion';
import {StCchef} from './st-cchef/Full';
export const Root: React.FC = () => <Composition id="StCchef" component={StCchef} width={1080} height={1920} fps={30} durationInFrames={931} />;
