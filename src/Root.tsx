import React from 'react';
import {Composition} from 'remotion';
import {StCcop} from './st-ccop/Full';
export const Root: React.FC = () => <Composition id="StCcop" component={StCcop} width={1080} height={1920} fps={30} durationInFrames={1164} />;
