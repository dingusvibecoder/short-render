import React from 'react';
import {Composition} from 'remotion';
import {StXskin} from './st-xskin/Full';
export const Root: React.FC = () => <Composition id="StXskin" component={StXskin} width={1080} height={1920} fps={30} durationInFrames={1156} />;
