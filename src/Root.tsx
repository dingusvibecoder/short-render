import React from 'react';
import {Composition} from 'remotion';
import {ExBhouse} from './ex-bhouse/Full';
export const Root: React.FC = () => <Composition id="ExBhouse" component={ExBhouse} width={1080} height={1920} fps={30} durationInFrames={974} />;
