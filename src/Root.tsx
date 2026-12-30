import React from 'react';
import {Composition} from 'remotion';
import {StKweather} from './st-kweather/Full';
export const Root: React.FC = () => <Composition id="StKweather" component={StKweather} width={1080} height={1920} fps={30} durationInFrames={732} />;
