import React from 'react';
import {Composition} from 'remotion';
import {StKfood} from './st-kfood/Full';
export const Root: React.FC = () => <Composition id="StKfood" component={StKfood} width={1080} height={1920} fps={30} durationInFrames={930} />;
