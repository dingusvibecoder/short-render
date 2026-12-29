import React from 'react';
import {Composition} from 'remotion';
import {StTblink} from './st-tblink/Full';
export const Root: React.FC = () => <Composition id="StTblink" component={StTblink} width={1080} height={1920} fps={30} durationInFrames={1147} />;
