import React from 'react';
import {Composition} from 'remotion';
import {StRspoon} from './st-rspoon/Full';
export const Root: React.FC = () => <Composition id="StRspoon" component={StRspoon} width={1080} height={1920} fps={30} durationInFrames={929} />;
