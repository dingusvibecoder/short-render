import React from 'react';
import {Composition} from 'remotion';
import {StCakelie} from './st-cakelie/Full';
export const Root: React.FC = () => <Composition id="StCakelie" component={StCakelie} width={1080} height={1920} fps={30} durationInFrames={551} />;
