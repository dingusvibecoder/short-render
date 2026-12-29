import React from 'react';
import {Composition} from 'remotion';
import {Amazon} from './amazon/Full';
export const Root: React.FC = () => <Composition id="Amazon" component={Amazon} width={1080} height={1920} fps={30} durationInFrames={1246} />;
