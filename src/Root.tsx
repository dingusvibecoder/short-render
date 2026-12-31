import React from 'react';
import {Composition} from 'remotion';
import {StZnumbers} from './st-znumbers/Full';
export const Root: React.FC = () => <Composition id="StZnumbers" component={StZnumbers} width={1080} height={1920} fps={30} durationInFrames={1243} />;
